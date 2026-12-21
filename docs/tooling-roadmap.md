# Security tooling expansion roadmap

| Tool | Deliverable | Status |
|---|---|---|
| YARA | Benign marker rule and positive/negative checks | Added; execution pending |
| Wireshark / TShark | Analyze self-generated DNS traffic in an isolated lab | Proposed |
| Volatility 3 | Document analysis of an authorized training memory image | Proposed |
| CyberChef | Reproducible encoding and hash recipes with synthetic inputs | Proposed |
| Trivy | Scan a local sample dependency manifest; document findings | Proposed |
| VirusTotal / OTX | Opt-in hash reputation lookup via official APIs, no file uploads | Proposed |
| Restic | Automated restore drill in isolated CI runner | Proposed |

For each module document scope, prerequisites, commands, expected and observed results, false positives and limitations. Never commit secrets, customer data or untrusted executables.
