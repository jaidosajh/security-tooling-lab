# Static reverse engineering
Install Ghidra and its required JDK from official release instructions. Build with `bash reverse/build.sh`. In Ghidra GUI create a non-shared project, import `evidence/reverse/sample`, auto-analyze, inspect main and checksum and compare against `reverse/sample.c`. For headless analysis set GHIDRA_HOME and run `bash reverse/analyze.sh`. Inspect functions.tsv and record tool versions and findings. No untrusted binary is required.

Reference: https://ghidra.re/ghidra_docs/GhidraClass/Beginner/Introduction_to_Ghidra_Student_Guide.html
