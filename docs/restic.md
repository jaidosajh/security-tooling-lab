# Restic recovery drill
Install Restic from its official distribution. Run `bash backup/restic_drill.sh` from the root on Linux. The script creates a temporary encrypted repository with a random password, backs up a synthetic file, checks repository data, restores to a separate directory and compares bytes. The temporary repository is removed on exit. This is not a production backup configuration. Production requires independent storage, restricted credentials, retention and restore objectives.

Reference: https://restic.readthedocs.io/en/stable/050_restore.html
