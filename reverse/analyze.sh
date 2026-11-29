#!/usr/bin/env bash
set -euo pipefail
: "${GHIDRA_HOME:?Set GHIDRA_HOME}"
root=$(pwd)
project=$(mktemp -d)
trap 'rm -rf -- "$project"' EXIT
bash reverse/build.sh
rm -f -- evidence/reverse/functions.tsv
"$GHIDRA_HOME/support/analyzeHeadless" "$project" portfolio -import "$root/evidence/reverse/sample" -scriptPath "$root/reverse/ghidra_scripts" -postScript ExportFunctions.java "$root/evidence/reverse/functions.tsv" -analysisTimeoutPerFile 120
test -s evidence/reverse/functions.tsv
