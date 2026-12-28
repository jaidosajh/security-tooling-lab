# Security Tooling & OSINT Automation Lab

[![Offline lab checks](https://github.com/jaidosajh/security-tooling-lab/actions/workflows/tests.yml/badge.svg)](https://github.com/jaidosajh/security-tooling-lab/actions/workflows/tests.yml)

A defensive engineering portfolio covering reproducible backup recovery, static binary analysis and evidence-driven open-source intelligence. All examples use synthetic data or self-authored programs.

| Module | Tools | Demonstration |
|---|---|---|
| Recovery | Restic, SHA-256 | Encrypted local backup, repository check, isolated restore, byte verification |
| Reverse engineering | Ghidra, GCC, Java | Analyze a self-authored C executable; export function inventory using headless Ghidra |
| OSINT | Python, CSV, JSON | Normalize, deduplicate and correlate explicitly supplied public-source observations with source provenance |
| Detection engineering | YARA | Benign marker rule with positive and negative regression fixtures |

## Architecture
```mermaid
flowchart LR
  A[Synthetic files] --> B[Restic recovery drill] --> E[Local evidence]
  C[Self-authored C program] --> D[Ghidra static analysis] --> E
  F[Authorized public-source exports] --> G[Offline OSINT pipeline] --> E
  H[Synthetic text fixtures] --> I[YARA rule checks] --> E
```

## Quick start
Python 3.10+; no Python dependencies. Run from repository root:
```bash
python -m unittest discover -s tests -v
python osint/correlate.py samples/observations.csv --output evidence/osint.json
bash backup/restic_drill.sh
bash reverse/build.sh
# Optional: install YARA first
bash detection/check_yara.sh
# Set GHIDRA_HOME to your installed Ghidra directory first
bash reverse/analyze.sh
```
Restic and Ghidra are optional external prerequisites. See [recovery](docs/restic.md), [reverse engineering](docs/ghidra.md), [OSINT](docs/osint.md), and [validation](docs/validation.md).

## Detection engineering and roadmap

See [YARA lab](docs/yara.md) and [tooling expansion roadmap](docs/tooling-roadmap.md). The original offline CI run [passed](https://github.com/jaidosajh/security-tooling-lab/actions/runs/46228694691); new YARA checks require execution before claiming success.

## Scope and status
Offline tests exercise the OSINT pipeline. The Restic and Ghidra workflows require local installations and are not claimed as validated until executed. OSINT imports observations from explicitly authorized sources; it does not crawl sites, query people, scan hosts, or bypass access controls. No live customer data, keys or binary samples are committed. Evidence stays local by default. See [security policy](SECURITY.md).

Author: Jai Dosajh — cybersecurity and systems administration portfolio.

## Additional maintenance module

See [ghidra validation](docs/ghidra-validation.md) for scope, usage and validation limitations.
