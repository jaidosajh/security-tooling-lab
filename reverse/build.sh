#!/usr/bin/env bash
set -euo pipefail
mkdir -p evidence/reverse
cc -O0 -g -Wall -Wextra -o evidence/reverse/sample reverse/sample.c
sha256sum evidence/reverse/sample > evidence/reverse/sample.sha256
