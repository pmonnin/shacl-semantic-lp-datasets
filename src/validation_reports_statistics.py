import argparse
import collections
import csv
import logging
import pickle
import rdflib
import tqdm

from utils.logging_utils import get_logger
from utils.shacl_utils import SH

# A violation is identified by (focus node, source shape, path, constraint component, value), value being None when the
# result has none (e.g., MinCount, MaxCount). Results are blank nodes, so they can only be matched across reports by
# their content
Violation = tuple[rdflib.term.Node, rdflib.term.Node, rdflib.term.Node, rdflib.term.Node, rdflib.term.Node | None]
IdTriple = tuple[int, int, int]


def load_violations(report_file: str, logger: logging.Logger) -> set[Violation]:
    logger.info(f"Load validation report from {report_file}")
    g = rdflib.Graph().parse(report_file)

    violations = set()
    results = list(g.subjects(rdflib.RDF.type, SH.ValidationResult))
    for r in tqdm.tqdm(results):
        violations.add((
            g.value(r, SH.focusNode),
            g.value(r, SH.sourceShape),
            g.value(r, SH.resultPath),
            g.value(r, SH.sourceConstraintComponent),
            g.value(r, SH.value),
        ))

    # Each result must have its own key, otherwise distinct violations would be merged
    assert len(violations) == len(results), f"{len(results) - len(violations)} results share the same key"

    logger.info(f"{len(violations)} violations")
    return violations


def non_conformant_nodes(violations: set[Violation]) -> set[rdflib.term.Node]:
    return {v[0] for v in violations}


def component_name(component: rdflib.term.Node) -> str:
    return str(component).removeprefix(str(SH)).removesuffix("ConstraintComponent")


def percent(n: int, total: int) -> str:
    return f"{(n / total * 100):.2f} %" if total else "n/a"


def load_id_triples(file_path: str) -> set[IdTriple]:
    with open(file_path, "r") as f:
        return {(int(r[0]), int(r[1]), int(r[2])) for r in csv.reader(f, delimiter="\t")}


def link_violations_to_test_triples(violations: set[Violation], test_triples: set[IdTriple],
                                    safe2iri: dict[str, str], ent2id: dict[str, int],
                                    rel2id: dict[str, int]) -> dict[Violation, set[IdTriple]]:
    """
    Link each violation that differs between Train+val and Full (fixed or introduced) to the test triples causing it.
    Since the rdf:type and TBox triples are the same in all graphs, only the test triples can change the violations:
    * a violation with a value t on path r of node h is caused by the test triple (h, r, t)
    * a violation without value (e.g., MinCount, MaxCount) on path r of node h is caused by the test triples (h, r, *)
    :param violations: violations fixed or introduced by the test triples
    :param test_triples: test triples as (head id, relation id, tail id)
    :param safe2iri: mapping from safe IRIs (used in reports) to original IRIs, for the IRIs that were encoded
    :param ent2id: mapping from entity IRIs to ids
    :param rel2id: mapping from relation IRIs to ids
    :return: mapping from each violation to its (non-empty) set of test triples
    """
    test_triples_by_head_rel = collections.defaultdict(set)
    for t in test_triples:
        test_triples_by_head_rel[(t[0], t[1])].add(t)

    def to_id(node, mapping):
        return mapping[safe2iri.get(str(node), str(node))]

    linked = {}
    for v in violations:
        h, r = to_id(v[0], ent2id), to_id(v[2], rel2id)
        if v[4] is not None:
            triples = {(h, r, to_id(v[4], ent2id))} & test_triples
        else:
            triples = test_triples_by_head_rel[(h, r)]
        assert triples, f"No test triple linked to the violation {v}"
        linked[v] = triples

    return linked


def write_nodes_violations_section(f, from_name: str, to_name: str, from_violations: set[Violation],
                                   to_violations: set[Violation]):
    from_nodes = non_conformant_nodes(from_violations)
    to_nodes = non_conformant_nodes(to_violations)
    fixed = from_violations - to_violations
    introduced = to_violations - from_violations

    f.write("\n### Nodes\n")
    f.write(f"* Non-conformant nodes in {from_name}: {len(from_nodes)}\n")
    f.write(f"* Non-conformant nodes in {to_name}: {len(to_nodes)}\n")
    f.write(f"* Fixed nodes (non-conformant in {from_name}, conformant in {to_name}): {len(from_nodes - to_nodes)}\n")
    f.write(f"* Broken nodes (conformant in {from_name}, non-conformant in {to_name}): {len(to_nodes - from_nodes)}\n")

    f.write("\n### Violations\n")
    f.write(f"* Violations in {from_name}: {len(from_violations)}\n")
    f.write(f"* Violations in {to_name}: {len(to_violations)}\n")
    f.write(f"* Fixed violations: {len(fixed)}\n")
    f.write(f"* Introduced violations: {len(introduced)}\n\n")

    count = lambda violations: collections.Counter(component_name(v[3]) for v in violations)
    from_count, to_count, fixed_count, introduced_count = (count(from_violations), count(to_violations),
                                                           count(fixed), count(introduced))
    f.write(f"| Constraint component | {from_name} | {to_name} | Fixed | Introduced |\n")
    f.write("|---|---|---|---|---|\n")
    for c in sorted(from_count.keys() | to_count.keys()):
        f.write(f"| {c} | {from_count[c]} | {to_count[c]} | {fixed_count[c]} | {introduced_count[c]} |\n")


def main():
    parser = argparse.ArgumentParser(prog="validation_reports_statistics",
                                     description="Compare the violations of the validation reports of the train, "
                                                 "train+val and full datasets, and find the test triples that fix or "
                                                 "introduce violations")
    parser.add_argument("--report-full", dest="report_full_file", help="Validation report file on full dataset", required=True)
    parser.add_argument("--report-train", dest="report_train_file", help="Validation report file on train dataset", required=True)
    parser.add_argument("--report-train-val", dest="report_train_val_file", help="Validation report file on train+val dataset", required=True)
    parser.add_argument("--test-triples", dest="test_triples", help="Test triples file (ids)", required=True)
    parser.add_argument("--ent2id", dest="ent2id", help="Entity to ID file", required=True)
    parser.add_argument("--rel2id", dest="rel2id", help="Relation to ID file", required=True)
    parser.add_argument("--iri-map", dest="iri_map", help="Pickle file mapping each IRI that was encoded to its safe IRI",
                        required=True)
    parser.add_argument("--output-md", dest="output_md", help="Output Markdown file", required=True)
    parser.add_argument("--output-violations-full", dest="output_violations_full",
                        help="Output pickle file for the violations of the full dataset", required=True)
    parser.add_argument("--output-violations-train", dest="output_violations_train",
                        help="Output pickle file for the violations of the train dataset", required=True)
    parser.add_argument("--output-violations-train-val", dest="output_violations_train_val",
                        help="Output pickle file for the violations of the train+val dataset", required=True)
    parser.add_argument("--output-test-triples-fixing", dest="output_test_triples_fixing",
                        help="Output pickle file for the test triples (ids) that fix at least one violation",
                        required=True)
    parser.add_argument("--output-test-triples-introducing", dest="output_test_triples_introducing",
                        help="Output pickle file for the test triples (ids) that introduce at least one violation",
                        required=True)
    parser.add_argument("-l,--log-level", dest="log_level", help="Set the logging level", type=str,
                        default="INFO", choices=["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"])
    args = parser.parse_args()

    logger = get_logger(args.log_level)

    logger.info("validation_reports_statistics: start")

    full_violations = load_violations(args.report_full_file, logger)
    train_violations = load_violations(args.report_train_file, logger)
    train_val_violations = load_violations(args.report_train_val_file, logger)

    logger.info("Load test triples, entity and relation mappings, and IRI map")
    test_triples = load_id_triples(args.test_triples)
    ent2id = pickle.load(open(args.ent2id, "rb"))
    rel2id = pickle.load(open(args.rel2id, "rb"))
    safe2iri = {v: k for k, v in pickle.load(open(args.iri_map, "rb")).items()}

    # Effect of test triples (Train+val -> Full)
    logger.info("Link fixed and introduced violations to test triples")
    fixed = train_val_violations - full_violations
    introduced = full_violations - train_val_violations

    # Adding triples can only fix MinCount violations: the triples causing other violations are still in Full
    not_min_count = {component_name(v[3]) for v in fixed} - {"MinCount"}
    assert not not_min_count, f"Fixed violations of components other than MinCount: {not_min_count}"

    fixed_links = link_violations_to_test_triples(fixed, test_triples, safe2iri, ent2id, rel2id)
    introduced_links = link_violations_to_test_triples(introduced, test_triples, safe2iri, ent2id, rel2id)
    fixing_triples = set().union(*fixed_links.values())
    introducing_triples = set().union(*introduced_links.values())

    logger.info(f"Write statistics to {args.output_md}")
    with open(args.output_md, "w") as f:
        f.write("# Validation report statistics\n\n")
        f.write("Link prediction setting: models are trained on Train, tuned on Val and predict Test. "
                "The reference graph is Train+val, and Full = Train+val + Test triples.\n")

        f.write("\n## Effect of Test triples (Train+val → Full)\n")
        write_nodes_violations_section(f, "Train+val", "Full", train_val_violations, full_violations)

        both = fixing_triples & introducing_triples
        neutral = test_triples - fixing_triples - introducing_triples
        f.write("\n### Test triples\n")
        f.write(f"* Test triples: {len(test_triples)}\n")
        f.write(f"* Fixing at least one violation: {len(fixing_triples)} "
                f"({percent(len(fixing_triples), len(test_triples))})\n")
        f.write(f"* Introducing at least one violation: {len(introducing_triples)} "
                f"({percent(len(introducing_triples), len(test_triples))})\n")
        f.write(f"* Both fixing and introducing: {len(both)} ({percent(len(both), len(test_triples))})\n")
        f.write(f"* Neutral (neither fixing nor introducing): {len(neutral)} "
                f"({percent(len(neutral), len(test_triples))})\n")

        f.write("\n## Context: effect of Val triples (Train → Train+val)\n")
        write_nodes_violations_section(f, "Train", "Train+val", train_violations, train_val_violations)

        f.write("\n## Context: effect of Val and Test triples (Train → Full)\n")
        write_nodes_violations_section(f, "Train", "Full", train_violations, full_violations)

    logger.info("Save violations and test triples")
    pickle.dump(full_violations, open(args.output_violations_full, "wb"))
    pickle.dump(train_violations, open(args.output_violations_train, "wb"))
    pickle.dump(train_val_violations, open(args.output_violations_train_val, "wb"))
    pickle.dump(fixing_triples, open(args.output_test_triples_fixing, "wb"))
    pickle.dump(introducing_triples, open(args.output_test_triples_introducing, "wb"))

    logger.info("validation_reports_statistics: done")


if __name__ == '__main__':
    main()
