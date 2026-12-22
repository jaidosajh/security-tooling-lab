"""Offline correlation of authorized domain and hash observations."""
import argparse
import csv
import json
import re
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

FIELDS = {"kind", "value", "source", "observed"}

def normalize(kind, value):
    value = value.strip().lower()
    if kind == "sha256" and re.fullmatch(r"[0-9a-f]{64}", value):
        return value
    if kind == "domain":
        value = value.rstrip(".").encode("idna").decode("ascii")
        labels = value.split(".")
        if len(value) <= 253 and len(labels) >= 2 and all(re.fullmatch(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?", x) for x in labels) and not labels[-1].isdigit():
            return value
    raise ValueError(f"Invalid {kind} observation")

def correlate(rows):
    grouped = {}
    for row in rows:
        if set(row) != FIELDS or any(not isinstance(v, str) for v in row.values()):
            raise ValueError("Invalid observation schema")
        kind = row["kind"].strip().lower()
        value = normalize(kind, row["value"])
        source = row["source"].strip()
        url = urlsplit(source)
        if (url.scheme != "https" or not url.hostname or url.username is not None
                or url.password is not None or "?" in source or "#" in source
                or any(ch.isspace() or ord(ch) < 32 or ord(ch) == 127 for ch in row["source"])):
            raise ValueError("Use a public HTTPS provenance URL without credentials, query or fragment")
        observed = date.fromisoformat(row["observed"]).isoformat()
        grouped.setdefault((kind, value), set()).add((source, observed))
    return [{"kind": k, "value": v, "source_count": len({s for s, _ in records}),
             "observations": [{"source": s, "observed": d} for s, d in sorted(records)]}
            for (k, v), records in sorted(grouped.items())]

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    with args.input.open(encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        if set(reader.fieldnames or []) != FIELDS or len(reader.fieldnames or []) != len(FIELDS):
            parser.error("Invalid CSV header")
        report = correlate(reader)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)
        f.write("\n")

if __name__ == "__main__":
    main()
