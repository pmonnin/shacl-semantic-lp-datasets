# shacl-semantic-lp-datasets

Link prediction datasets based on the YAGO3-10, NELL-995, and DB100k standard link prediction datasets, enriched with RDFS semantics and SHACL shapes.

## Description 

Link prediction datasets based on the YAGO3-10, NELL-995, and DB100k standard link prediction datasets.

These datasets were bootstrapped from the semantically enriched version of these datasets, available on [Zenodo](https://zenodo.org/records/17438317)
and [Github](https://github.com/Wimmics/semantically-enriched-link-prediction-datasets). 
See the associated publication for more details on the semantically enriched datasets [[1]](#ref-1).

From these datasets, SHACL shapes were mined using QSE [[2]](#ref-2) and later used to enrich the link prediction datasets. 

## Dataset structure

Datasets are available in the ``data/`` folder and are structured as follows:

* The ``original-dataset/`` folder contains the original dataset: 
    * The dataset splits **train2id.txt**, **test2id.txt** and **valid2id.txt**
    * The dataset splits variants including the explicit modeling of inverse relations **train2id_inv.txt**, **test2id_inv.txt** and **valid2id_inv.txt**
    * a `pickle/` folder containing different __pickle__ dictionaries
      * **ent2id** translating each entity to its related **id** (int)
      * **rel2id** translating each relation to its related **id** (int)
      * **class2id** translating each class to its related **id** (int)
      * **inst_type** linking ids of entities to their types (no inferred types included)
      * **inst_type_all** linking ids of entities to their types (including those that were got from subsumption axiom closure in any dataset, and domain/range in YAGO3-10+ and NELL-995+)
      * **classid2entid** linking ids of classes to the ids of their instances (including those that were inferred from subsumption axiom closure in any dataset, and domain/range in YAGO3-10+ and NELL-995+)
      * **subclassof2id** linking ids of classes to their direct superclasses ids (set of ids)
      * **subclassof_all2id** linking ids of classes to their direct and indirect superclasses ids (set of ids)
      * **rid2domid** linking predicates ids to their related domain classes ids (set of ids)
      * **rid2rangeid** linking predicates ids to their related range classes ids (set of ids)
      * **observed_tails_original_kg** contains a head/relation/tail index of the dataset in the form of nested dictionaries using ids of entities and relations
      * **observed_heads_original_kg** contains a tail/relation/head index of the dataset in the form of nested dictionaries using ids of entities and relations
      * **observed_tails_inv** is an equivalent of **observed_tails_original_kg** that also contains explicit modeling of inverse relations
      * **observed_heads_inv** is an equivalent of **observed_heads_original_kg** that also contains explicit modeling of inverse relations
* The ``cleaned-dataset/`` folder has the same structure as ``original-dataset/`` and contains the cleaned original dataset (see [Re-building the datasets](#re-building-the-datasets))
* The ``reconstructed-datasets/`` folder contains: 
  * The full dataset grouping triples from the train/val/test splits and the TBox axioms
  * The train+TBox dataset
  * The train+val+TBox dataset
* The ``qse-shapes/`` folder contains the SHACL shapes mined by QSE on the full dataset, and their statistics 
* The ``cleaned-shapes/`` folder contains the cleaned SHACL shapes and their statistics (removing ``rdf:type`` paths and ``sh:node`` constraints, see [Re-building the datasets](#re-building-the-datasets))
* The ``validation-reports/`` folder contains:
  * The validation reports and their statistics for the full dataset, the train+TBox dataset and the train+val+TBox dataset, using safe IRIs (where invalid characters are URL encoded)
  * **iri_map** linking each IRI that was encoded to its safe IRI (IRIs that are not in this dictionary are unchanged)
  * **violations_full**, **violations_train** and **violations_train+val**, the sets of violations of each validation report. Each violation is a tuple ``(focus node, source shape, path, constraint component, value)`` of rdflib terms with safe IRIs, where ``value`` is ``None`` when the violation has none (e.g., ``sh:minCount``, ``sh:maxCount``). Non-conformant nodes are the focus nodes of these violations
  * **test_triples_fixing** and **test_triples_introducing**, the sets of test triples ``(head id, relation id, tail id)`` that fix, respectively introduce, at least one violation when added to the train+val dataset

## Re-building the datasets

1. Download the [original datasets](https://zenodo.org/record/17438317)
2. Clean the original datasets
   * Values of the pickles linking ids to sets of ids (**inst_type**, **inst_type_all**, **classid2entid**, **subclassof2id**, **subclassof_all2id**, **rid2domid**, **rid2rangeid**) that are stored as lists are converted to sets, only when it is lossless (no duplicates and only int elements). In the original datasets, this concerns **classid2entid** in all datasets and **subclassof_all2id** in DB100k+
   * In NELL-995+, entities, relations and classes do not have valid IRIs (e.g., ``concept:city:paris``, or coordinates such as ``48.59,-53.73``). They are prefixed with ``http://nell.example.org/`` (e.g., ``http://nell.example.org/concept:city:paris``) in **ent2id**, **rel2id** and **class2id**
   * In DB100k+, IRIs are wrapped in angle brackets in **ent2id**, **rel2id** and **class2id** (e.g., ``<http://dbpedia.org/resource/Paris>``). These brackets are removed so that all datasets use bare IRIs
   * In DB100k+, 8 entities do not have absolute IRIs (``unk``, ``?autoplay=true``, ``listen.pls``, ``index.html``, ``en``, ``index.php``, ``www.monolithgraphics.com``, ``player.html``). They are prefixed with ``http://db100k.example.org/`` (e.g., ``http://db100k.example.org/unk``).
   * Dataset splits and other pickles are copied unchanged
   * See the ``dataset_cleaning.py`` Python script that performs this cleaning procedure
   * See [``dataset_cleaning_all.sh``](dataset_cleaning_all.sh)
   * See folders ``cleaned-dataset/``
3. Reconstruct the datasets from the cleaned datasets
   * Full dataset merging train/val/test sets and TBox axioms
   * Only train set + TBox axioms
   * Only train set + val set + TBox axioms
   * See the ``dataset_reconstruct.py`` Python script that groups all triples from the train/val (optional)/test (optional) splits and the TBox axioms
   * See [``dataset_reconstruct_all.sh``](dataset_reconstruct_all.sh)
   * See folders ``reconstructed-datasets/``
4. Use [QSE](https://github.com/dkw-aau/qse) to mine SHACL shapes from the full datasets
   * Using a confidence of 0.8 and a support of 100
   * Using a fixed version of QSE from the Wimmics team (provided by [Camille Juigné](https://cjuigne.github.io/cjuigne/)), not yet publicly available, vendored as [``vendor/qse-wimmics.jar``](vendor/qse-wimmics.jar) (QSE is distributed under the MIT license)
   * Shape IRIs include the dataset name (``annotate_dataset_in_shape_name=true``) so that shapes of different datasets do not collide
   * See the configuration files ``qse-shapes/qse_config.properties`` (one per dataset)
   * See [``qse_mine_all.sh``](qse_mine_all.sh)
   * See also [``qse_mine_all_ram_510heap.sh``](qse_mine_all_ram_510heap.sh), which runs QSE in RAM (``/dev/shm``) with a 510 GB heap, to avoid QSE's heavy I/O on network filesystems (used for YAGO3-10+)
   * See folders ``qse-shapes/``
5. Compute statistics on the mined shapes
   * See the ``shapes_statistics.py`` Python script to get statistics about the mined SHACL shapes 
   * See [``qse_shapes_statistics_all.sh``](qse_shapes_statistics_all.sh)
   * See folders ``qse-shapes/``
6. Clean shapes
    * Remove ``rdf:type`` paths: PropertyShapes whose only path is ``rdf:type`` are removed, the others only lose their ``rdf:type`` path. NodeShapes left without constraints are then removed (see below)
    * Remove ``sh:node`` constraints (see below)
    * See the ``shapes_cleaning.py`` Python script that performs this cleaning procedure
    * See [``qse_shapes_cleaning_all.sh``](qse_shapes_cleaning_all.sh)
    * See folders ``cleaned-shapes/``

> [!IMPORTANT]
> **Cleaned shapes do not contain ``rdf:type`` paths.**
> Link prediction models only predict triples between entities, not ``rdf:type`` triples.
> Constraints on ``rdf:type`` paths cannot be affected by predictions and are therefore of no use to assess them.
>
> **Cleaned shapes do not contain ``sh:node`` constraints.**
> QSE adds ``sh:node <NodeShape of C>`` next to each ``sh:class C`` constraint, which requires each object of the property to also conform to the shape of ``C``, whose own ``sh:node`` constraints apply to its objects, and so on along the graph.
> With such constraints, a single violation makes all the nodes that link to the violating node, directly or through a chain of links, non-conformant as well.
> As these datasets are meant for link prediction, validation reports should reflect, for each node, the violations caused by its own triples, so that the effect of adding or removing a triple on validation can be measured precisely, without inflating the number of non-conformant nodes.
> Removing ``sh:node`` constraints also avoids pyshacl failing with ``Validation path too deep!`` on YAGO3-10+, where entities are linked along long chains of shapes that reference each other.
> No type check is lost: ``sh:class`` still checks the classes of the nodes a node links to, and each node is still validated against the shapes of its own classes (``sh:targetClass``).

7. Compute statistics on the mined shapes
    * See the ``shapes_statistics.py`` Python script to get statistics about the cleaned SHACL shapes 
    * See [``cleaned_shapes_statistics_all.sh``](cleaned_shapes_statistics_all.sh)
    * See folders ``cleaned-shapes/``
8. Compute validation reports on full datasets, train+TBox, and train+val+TBox datasets
    * See the ``validate_graph.py`` Python script to compute validation reports on the datasets
    * Take into account that validation reports use safe IRIs, as some IRIs are invalid (e.g., the YAGO3-10+ dataset contains ``"`` in IRIs). The **iri_map** dictionary links each original IRI that was encoded to its safe IRI. To move from safe IRIs back to the original ones, invert it (the encoding is injective) and leave IRIs that are not in it unchanged, e.g., ``safe2iri = {v: k for k, v in iri_map.items()}`` then ``safe2iri.get(safe_iri, safe_iri)``
    * See [``validate_graph_all.sh``](validate_graph_all.sh)
9. Compute validation reports statistics and extract the violations of each dataset, and the test triples that fix or introduce violations
    * In the link prediction setting, models are trained on the train set, tuned on the val set and predict the test set. The reference graph is therefore the train+val+TBox dataset. The main statistics compare it with the full dataset (train+val → full), i.e., they measure the effect of adding only the test triples on conformance (nodes and violations fixed or introduced, by constraint component, and test triples fixing or introducing violations). Two other comparisons are given as context: adding only the val triples (train → train+val), and adding the val and test triples together (train → full)
    * Violations are compared across reports by their ``(focus node, source shape, path, constraint component, value)`` tuple, as results are blank nodes
    * As ``rdf:type`` and TBox triples are the same in all datasets, a violation fixed or introduced by the test triples is linked to the test triple ``(h, r, t)`` when it has a value ``t`` on the path ``r`` of the node ``h``, and to all the test triples ``(h, r, *)`` otherwise. Adding triples can only fix ``sh:minCount`` violations
    * See the ``validation_reports_statistics.py`` Python script to get statistics about the validation reports 
    * See [``validation_reports_statistics_all.sh``](validation_reports_statistics_all.sh)``

## Requirements

* Python 3.13
* [requirements.txt](requirements.txt)
* Java 21 (to run QSE)

The [environment.yml](environment.yml) conda environment provides all of them: ``conda env create -f environment.yml``

## References

1. <span id=ref-1>Nicolas Robert, Pierre Monnin, Catherine Faron. Semantically Enriched Datasets for Link Prediction:
DB100k+, NELL-995+ and YAGO3-10+. 1st International Workshop on Advanced Neuro-Symbolic
Applications Co-located with ECAI 2025, Oct 2025, Bologna, Italy. [[paper]](https://hal.science/hal-05291884v1)</span>
2. <span id=ref-2>Kashif Rabbani, Matteo Lissandrini, Katja Hose. Extraction of Validating Shapes from very large 
Knowledge Graphs. Proc. VLDB Endow. 16(5): 1023-1032 (2023). [[paper]](https://www.vldb.org/pvldb/vol16/p1023-rabbani.pdf)</span>

## Funding acknowledgement

These datasets are part of the [SHACKLE project](https://pmonnin.github.io/shackle.html) that has received funding from the European Union, via the oc2-2024-TES-02 call issued and implemented by the ENFIELD project, under the grant agreement No 101120657. 
This work was supported by the French government through the France 2030 investment plan managed by the National Research Agency (ANR), as part of the Initiative of Excellence Université Côte d’Azur under reference number ANR- 15-IDEX-01.
