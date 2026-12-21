# Validation report statistics

Link prediction setting: models are trained on Train, tuned on Val and predict Test. The reference graph is Train+val, and Full = Train+val + Test triples.

## Effect of Test triples (Train+val → Full)

### Nodes
* Non-conformant nodes in Train+val: 11083
* Non-conformant nodes in Full: 10925
* Fixed nodes (non-conformant in Train+val, conformant in Full): 158
* Broken nodes (conformant in Train+val, non-conformant in Full): 0

### Violations
* Violations in Train+val: 11226
* Violations in Full: 10933
* Fixed violations: 293
* Introduced violations: 0

| Constraint component | Train+val | Full | Fixed | Introduced |
|---|---|---|---|---|
| MinCount | 11226 | 10933 | 293 | 0 |

### Test triples
* Test triples: 5000
* Fixing at least one violation: 159 (3.18 %)
* Introducing at least one violation: 0 (0.00 %)
* Both fixing and introducing: 0 (0.00 %)
* Neutral (neither fixing nor introducing): 4841 (96.82 %)

## Context: effect of Val triples (Train → Train+val)

### Nodes
* Non-conformant nodes in Train: 11243
* Non-conformant nodes in Train+val: 11083
* Fixed nodes (non-conformant in Train, conformant in Train+val): 160
* Broken nodes (conformant in Train, non-conformant in Train+val): 0

### Violations
* Violations in Train: 11560
* Violations in Train+val: 11226
* Fixed violations: 334
* Introduced violations: 0

| Constraint component | Train | Train+val | Fixed | Introduced |
|---|---|---|---|---|
| MinCount | 11560 | 11226 | 334 | 0 |

## Context: effect of Val and Test triples (Train → Full)

### Nodes
* Non-conformant nodes in Train: 11243
* Non-conformant nodes in Full: 10925
* Fixed nodes (non-conformant in Train, conformant in Full): 318
* Broken nodes (conformant in Train, non-conformant in Full): 0

### Violations
* Violations in Train: 11560
* Violations in Full: 10933
* Fixed violations: 627
* Introduced violations: 0

| Constraint component | Train | Full | Fixed | Introduced |
|---|---|---|---|---|
| MinCount | 11560 | 10933 | 627 | 0 |
