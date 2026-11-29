# Validation and evidence
| Check | Expected | Status |
|---|---|---|
| Python tests | All tests pass | Run locally or CI |
| Synthetic CSV | Two indicators; domain has two source URLs | Run offline pipeline |
| C compilation | Benign executable built | Run build script |
| Restic | Restored bytes match | Pending installed Restic |
| Ghidra | Function inventory | Pending installed Ghidra/JDK |

Record date, tool versions, input hash, expected/observed output, result and limitations. No production validation is claimed.
