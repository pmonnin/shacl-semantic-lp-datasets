# Validation report statistics

Link prediction setting: models are trained on Train, tuned on Val and predict Test. The reference graph is Train+val, and Full = Train+val + Test triples.

## Effect of Test triples (Train+val → Full)

### Nodes
* Non-conformant nodes in Train+val: 76
* Non-conformant nodes in Full: 76
* Fixed nodes (non-conformant in Train+val, conformant in Full): 0
* Broken nodes (conformant in Train+val, non-conformant in Full): 0

### Violations
* Violations in Train+val: 126
* Violations in Full: 126
* Fixed violations: 0
* Introduced violations: 0

| Constraint component | Train+val | Full | Fixed | Introduced |
|---|---|---|---|---|
| Class | 4 | 4 | 0 | 0 |
| Or | 122 | 122 | 0 | 0 |

### Test triples
* Test triples: 3992
* Fixing at least one violation: 0 (0.00 %)
* Introducing at least one violation: 0 (0.00 %)
* Both fixing and introducing: 0 (0.00 %)
* Neutral (neither fixing nor introducing): 3992 (100.00 %)

## Context: effect of Val triples (Train → Train+val)

### Nodes
* Non-conformant nodes in Train: 76
* Non-conformant nodes in Train+val: 76
* Fixed nodes (non-conformant in Train, conformant in Train+val): 0
* Broken nodes (conformant in Train, non-conformant in Train+val): 0

### Violations
* Violations in Train: 126
* Violations in Train+val: 126
* Fixed violations: 0
* Introduced violations: 0

| Constraint component | Train | Train+val | Fixed | Introduced |
|---|---|---|---|---|
| Class | 4 | 4 | 0 | 0 |
| Or | 122 | 122 | 0 | 0 |

## Context: effect of Val and Test triples (Train → Full)

### Nodes
* Non-conformant nodes in Train: 76
* Non-conformant nodes in Full: 76
* Fixed nodes (non-conformant in Train, conformant in Full): 0
* Broken nodes (conformant in Train, non-conformant in Full): 0

### Violations
* Violations in Train: 126
* Violations in Full: 126
* Fixed violations: 0
* Introduced violations: 0

| Constraint component | Train | Full | Fixed | Introduced |
|---|---|---|---|---|
| Class | 4 | 4 | 0 | 0 |
| Or | 122 | 122 | 0 | 0 |
