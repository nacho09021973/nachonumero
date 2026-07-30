#!/usr/bin/env python3
"""Validate a /comite decision brief with the locally ported governance gate."""
import re
import sys


REQUIRED_HEADINGS = [
    "## 1. Decision question",
    "## 2. Verified state",
    "## 3. Dossier",
    "## 4. Expert briefs",
    "### Reproducibility engineer brief",
    "### Mathematician brief",
    "### Physicist brief",
    "## 5. Falsifier attack",
    "## 6. Pre-registration verdict",
    "## 7. Literature verdict",
    "## 8. Synthesis",
    "## 9. Next-step spec",
    "## 10. Verdict",
    "## 11. User sign-off",
]
NEW_ROLE_HEADINGS = ["### Mathematical logic brief"]
PROCEED_VERDICTS = {
    "RECOMMEND_PROCEED_WITH_SCOPED_NEXT_STEP",
    "RECOMMEND_PROCEED_WITH_CAVEATS",
}
VALID_VERDICTS = PROCEED_VERDICTS | {
    "RECOMMEND_REVISE_AND_RECONVENE",
    "RECOMMEND_DO_NOT_PROCEED",
}


def check(path: str) -> list[str]:
    errors: list[str] = []
    try:
        text = open(path, encoding="utf-8").read()
    except OSError as exc:
        return [f"cannot read brief: {exc}"]

    for heading in REQUIRED_HEADINGS:
        if heading not in text:
            errors.append(f"missing required section heading: {heading!r}")

    match_number = re.search(r"comite_decision_(\d{3})_", path)
    requires_new_roles = match_number is None or int(match_number.group(1)) >= 9
    if requires_new_roles:
        for heading in NEW_ROLE_HEADINGS:
            if heading not in text:
                errors.append(f"missing required post-008 role heading: {heading!r}")

    leftovers = re.findall(r"\{\{[A-Z_]+\}\}", text)
    if leftovers:
        errors.append(f"unfilled template placeholders remain: {sorted(set(leftovers))}")

    verdict_match = re.search(
        r"^COMMITTEE_DECISION_VERDICT=(\S+)\s*$", text, re.MULTILINE
    )
    if not verdict_match:
        errors.append("no COMMITTEE_DECISION_VERDICT=<verdict> line found")
    elif verdict_match.group(1) not in VALID_VERDICTS:
        errors.append(
            f"invalid verdict {verdict_match.group(1)!r}; "
            f"must be one of {sorted(VALID_VERDICTS)}"
        )

    prereg_block = re.search(r"(?im)^\s*[-*]?\s*Verdict:\s*BLOCK\b", text)
    if (
        prereg_block
        and verdict_match
        and verdict_match.group(1) in PROCEED_VERDICTS
    ):
        errors.append(
            "pre-registration BLOCK present but overall verdict is a PROCEED verdict "
            f"({verdict_match.group(1)}) — forbidden by the freeze discipline"
        )
    return errors


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: check_comite_brief.py <brief.md>", file=sys.stderr)
        return 2
    errors = check(sys.argv[1])
    if errors:
        for error in errors:
            print(f"  - {error}", file=sys.stderr)
        print("BRIEF_CHECK=FAIL")
        return 1
    print("BRIEF_CHECK=PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
