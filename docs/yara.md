# YARA detection engineering

Install YARA from your distribution or official release. From the repository root run `bash detection/check_yara.sh`. The rule matches an intentionally planted harmless string. The positive fixture must match and the negative fixture must not. This demonstrates rule syntax, regression testing and false-positive controls, not real malware detection. Record the YARA version and actual results before claiming validation.

Reference: https://yara.readthedocs.io/
