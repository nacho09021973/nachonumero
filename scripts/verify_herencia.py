#!/usr/bin/env python3
"""Governance tool (not a rule-6 science artifact): re-checks every inherited-file sha256
recorded in docs/herencia_nachocausal.md's pin table against the actual content at the
pinned nachocausal commit. nachocausal is read-only from nachonumero's side; this only
reads it, never modifies it. Exits 1 on any mismatch or missing source."""
import re
import subprocess
import sys

NACHOCAUSAL = "/home/ignac/nachocausal"
PINNED_COMMIT = "bcd4633"
HERENCIA = "docs/herencia_nachocausal.md"

ROW_RE = re.compile(
    r"^\|\s*`(?P<path>research_program/[^`]+)`\s*\|\s*`(?P<blob>[0-9a-f]{40})`\s*\|"
    r"\s*`(?P<sha256>[0-9a-f]{64})`\s*\|",
    re.MULTILINE,
)


def main() -> int:
    try:
        text = open(HERENCIA).read()
    except FileNotFoundError:
        print(f"verify-herencia: {HERENCIA} not found")
        return 1

    rows = ROW_RE.findall(text)
    if not rows:
        print("verify-herencia: no inherited-file pin rows found — nothing to verify")
        return 0

    errors = []
    for path, blob, sha256 in rows:
        r = subprocess.run(
            ["git", "-C", NACHOCAUSAL, "show", f"{PINNED_COMMIT}:{path}"],
            capture_output=True,
        )
        if r.returncode != 0:
            errors.append(f"{path}: not found at nachocausal@{PINNED_COMMIT}")
            continue
        import hashlib
        actual_sha256 = hashlib.sha256(r.stdout).hexdigest()
        if actual_sha256 != sha256:
            errors.append(
                f"{path}: sha256 mismatch — herencia records {sha256}, "
                f"nachocausal@{PINNED_COMMIT} has {actual_sha256}"
            )
        blob_check = subprocess.run(
            ["git", "-C", NACHOCAUSAL, "cat-file", "-e", blob], capture_output=True
        )
        if blob_check.returncode != 0:
            errors.append(f"{path}: recorded blob {blob} not present in nachocausal's object store")

    if errors:
        print("verify-herencia: FAIL")
        for e in errors:
            print(f"  - {e}")
        return 1
    print(f"verify-herencia: OK ({len(rows)} inherited files re-checked against nachocausal@{PINNED_COMMIT})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
