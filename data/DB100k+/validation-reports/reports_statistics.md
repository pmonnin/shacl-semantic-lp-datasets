# Validation report statistics

Link prediction setting: models are trained on Train, tuned on Val and predict Test. The reference graph is Train+val, and Full = Train+val + Test triples.

## Effect of Test triples (Train+val → Full)

### Nodes
* Non-conformant nodes in Train+val: 5607
* Non-conformant nodes in Full: 5932
* Fixed nodes (non-conformant in Train+val, conformant in Full): 6
* Broken nodes (conformant in Train+val, non-conformant in Full): 331

### Violations
* Violations in Train+val: 7944
* Violations in Full: 8563
* Fixed violations: 10
* Introduced violations: 629

| Constraint component | Train+val | Full | Fixed | Introduced |
|---|---|---|---|---|
| Class | 7934 | 8563 | 0 | 629 |
| MinCount | 10 | 0 | 10 | 0 |

### Test triples
* Test triples: 50000
* Fixing at least one violation: 10 (0.02 %)
* Introducing at least one violation: 627 (1.25 %)
* Both fixing and introducing: 0 (0.00 %)
* Neutral (neither fixing nor introducing): 49363 (98.73 %)

## Context: effect of Val triples (Train → Train+val)

### Nodes
* Non-conformant nodes in Train: 5245
* Non-conformant nodes in Train+val: 5607
* Fixed nodes (non-conformant in Train, conformant in Train+val): 3
* Broken nodes (conformant in Train, non-conformant in Train+val): 365

### Violations
* Violations in Train: 7298
* Violations in Train+val: 7944
* Fixed violations: 9
* Introduced violations: 655

| Constraint component | Train | Train+val | Fixed | Introduced |
|---|---|---|---|---|
| Class | 7279 | 7934 | 0 | 655 |
| MinCount | 19 | 10 | 9 | 0 |

## Context: effect of Val and Test triples (Train → Full)

### Nodes
* Non-conformant nodes in Train: 5245
* Non-conformant nodes in Full: 5932
* Fixed nodes (non-conformant in Train, conformant in Full): 9
* Broken nodes (conformant in Train, non-conformant in Full): 696

### Violations
* Violations in Train: 7298
* Violations in Full: 8563
* Fixed violations: 19
* Introduced violations: 1284

| Constraint component | Train | Full | Fixed | Introduced |
|---|---|---|---|---|
| Class | 7279 | 8563 | 0 | 1284 |
| MinCount | 19 | 0 | 19 | 0 |
