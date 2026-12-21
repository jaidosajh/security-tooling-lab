#!/usr/bin/env bash
set -euo pipefail
command -v yara >/dev/null || { echo 'Install YARA first' >&2; exit 1; }
positive=$(yara detection/rules/lab_marker.yar detection/samples/positive.txt)
negative=$(yara detection/rules/lab_marker.yar detection/samples/negative.txt)
[[ "$positive" == Portfolio_Synthetic_Marker* ]]
[[ -z "$negative" ]]
echo 'Positive and negative fixture checks passed.'
