#!/usr/bin/env bash
set -euo pipefail
umask 077
command -v restic >/dev/null || { echo 'Install Restic first' >&2; exit 1; }
root=$(mktemp -d "${TMPDIR:-/tmp}/restic-lab.XXXXXXXX")
trap 'rm -rf -- "$root"' EXIT
unset RESTIC_REPOSITORY RESTIC_REPOSITORY_FILE RESTIC_PASSWORD RESTIC_PASSWORD_COMMAND RESTIC_PASSWORD_FILE
export RESTIC_REPOSITORY="$root/repo" RESTIC_PASSWORD_FILE="$root/password"
python3 -c 'import secrets; print(secrets.token_urlsafe(32))' > "$RESTIC_PASSWORD_FILE"
mkdir "$root/source" "$root/restore"
printf 'Synthetic backup fixture\n' > "$root/source/example.txt"
restic init
(cd "$root" && restic backup source)
restic snapshots
restic check --read-data
restic restore latest --target "$root/restore"
cmp "$root/source/example.txt" "$root/restore/source/example.txt"
mkdir -p evidence
sha256sum "$root/source/example.txt" | cut -d ' ' -f1 > evidence/restic-fixture.sha256
echo 'Restore verified byte-for-byte.'
