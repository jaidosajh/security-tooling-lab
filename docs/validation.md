# Validation and evidence
| Check | Expected | Status |
|---|---|---|
| Python tests | All tests pass | Passed in CI on 2026-12-21 |
| Synthetic CSV | Two indicators; domain has two source URLs | Pipeline completed in CI; inspect output for counts |
| C compilation | Benign executable built | Passed in CI on 2026-12-21 |
| Restic | Restored bytes match | Passed in isolated CI on 2026-12-21 |
| YARA | Positive and negative fixtures behave as expected | Passed in CI on 2026-12-21 |
| Ghidra | Function inventory | Pending installed Ghidra/JDK |

Record date, tool versions, input hash, expected/observed output, result and limitations. No production validation is claimed.

Evidence: [GitHub Actions run 50882528138](https://github.com/jaidosajh/security-tooling-lab/actions/runs/50882528138), commit `e30672389acc0b73a422f30d627960fa80bece2b`. Results apply to that revision only.
