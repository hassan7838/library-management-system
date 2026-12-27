# Real project metrics

| Metric | Old project | New project |
|---|---:|---:|
| Python files | 3 | 11 |
| Python lines | 531 | 528 |
| Longest function (lines) | 30 (`menu`) | 25 (`create_schema`) |
| Pylint duplicate-code blocks reported | 0 explicit blocks | 0 explicit blocks |
| Pylint score | 6.92/10 | 8.64/10 |
| Flake8 issues | 131 | 95 |
| Radon average complexity | A (1.65) | A (2.09) |
| Bandit issues by severity | Tool could not complete: 0 recorded, 2 files plus test skipped with AST error | Tool could not complete: 0 recorded, 11 files skipped with AST error |
| Tests | 12 passed, 0 failed | 11 passed, 0 failed |
| Coverage | No pytest-cov baseline run | 61% |

Measurements were taken with commands from `tools/analyse.sh`, pytest and Radon. Pylint and Flake8 are not zero-issue quality scores: warnings remain. The installed Bandit version hit Python 3.14 `ast.Num` incompatibility, so it produced no reliable severity count.
