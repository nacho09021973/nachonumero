#!/usr/bin/env python3
"""Governance tool (not a rule-6 science artifact): cross-checks figures/MANIFEST.json
entries against reality — each entry's recorded generator script must actually exist at
its recorded git_commit_at_generation. Closes the gap acta 002 found: `make audit` had
never validated this, which is why a dangling provenance reference passed a green audit.
Exits 1 on any mismatch."""
import json
import subprocess
import sys


def main() -> int:
    try:
        manifest = json.load(open("figures/MANIFEST.json"))
    except FileNotFoundError:
        print("verify-provenance: no MANIFEST.json — nothing to verify")
        return 0
    if not manifest:
        print("verify-provenance: empty MANIFEST — nothing to verify")
        return 0

    errors = []
    for fig_path, entry in manifest.items():
        commit = entry.get("git_commit_at_generation")
        generator = (entry.get("generator") or "").split(":")[0]
        if not commit or not generator:
            errors.append(f"{fig_path}: missing git_commit_at_generation or generator field")
            continue
        r = subprocess.run(["git", "cat-file", "-e", f"{commit}:{generator}"],
                           capture_output=True)
        if r.returncode != 0:
            errors.append(
                f"{fig_path}: generator '{generator}' does not exist at recorded commit "
                f"'{commit}' (dangling provenance reference)"
            )

    if errors:
        print("verify-provenance: FAIL")
        for e in errors:
            print(f"  - {e}")
        return 1
    print(f"verify-provenance: OK ({len(manifest)} entries checked)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
