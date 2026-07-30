#!/usr/bin/env python3
"""Fail-closed integrity checks for committed M0 figures and provenance.

For every MANIFEST entry this verifies the declared generator line, recorded
source commit, clean generation scope, current and committed artifact hashes,
generator blob identity, sidecar agreement, pinned environment identity, and
basic runtime metadata. It intentionally rejects the older, weaker records.
"""
from __future__ import annotations

import hashlib
import json
from datetime import datetime
from pathlib import Path
import re
import subprocess
import sys


ROOT = Path(".")
MANIFEST_PATH = Path("figures/MANIFEST.json")
LOCK_PATH = Path("env/pip-freeze.lock")
GENERATOR_RE = re.compile(r"^([^:]+):([1-9][0-9]*)$")


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def git_bytes(spec: str) -> bytes | None:
    result = subprocess.run(["git", "show", spec], capture_output=True)
    return result.stdout if result.returncode == 0 else None


def tracked_at_head(path: Path) -> bytes | None:
    return git_bytes(f"HEAD:{path.as_posix()}")


def parse_utc(value: object, field: str, errors: list[str], prefix: str):
    if not isinstance(value, str):
        errors.append(f"{prefix}: missing {field}")
        return None
    try:
        parsed = datetime.fromisoformat(value)
    except ValueError:
        errors.append(f"{prefix}: invalid ISO timestamp in {field}")
        return None
    if parsed.utcoffset() is None:
        errors.append(f"{prefix}: {field} is not timezone-aware")
    return parsed


def main() -> int:
    try:
        manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    except FileNotFoundError:
        print("verify-provenance: no MANIFEST.json — nothing to verify")
        return 0
    if not manifest:
        print("verify-provenance: empty MANIFEST — nothing to verify")
        return 0

    errors: list[str] = []
    manifest_head = tracked_at_head(MANIFEST_PATH)
    if manifest_head is None:
        errors.append("figures/MANIFEST.json is not committed at HEAD")
    elif manifest_head != MANIFEST_PATH.read_bytes():
        errors.append("figures/MANIFEST.json differs from its committed HEAD blob")

    lock_sha = sha256_file(LOCK_PATH)
    required_runtime = (
        "python",
        "numpy",
        "matplotlib",
        "freetype",
        "interpreter",
        "platform",
        "uname",
        "utc_start",
        "utc_end",
    )

    for fig_name, entry in sorted(manifest.items()):
        prefix = fig_name
        fig_path = Path(fig_name)
        series_path = Path(entry.get("series") or "")
        generator_spec = entry.get("generator") or ""
        match = GENERATOR_RE.fullmatch(generator_spec)
        if not match:
            errors.append(f"{prefix}: generator must be path:positive-line")
            continue
        generator_path = Path(match.group(1))
        generator_line = int(match.group(2))
        commit = entry.get("git_commit_at_generation")
        if not isinstance(commit, str) or not commit:
            errors.append(f"{prefix}: missing git_commit_at_generation")
            continue

        ancestor = subprocess.run(
            ["git", "merge-base", "--is-ancestor", commit, "HEAD"],
            capture_output=True,
        )
        if ancestor.returncode != 0:
            errors.append(f"{prefix}: source commit {commit} is not an ancestor of HEAD")

        generator_blob = git_bytes(f"{commit}:{generator_path.as_posix()}")
        if generator_blob is None:
            errors.append(
                f"{prefix}: generator {generator_path} absent at source commit {commit}"
            )
            continue
        if generator_line > len(generator_blob.splitlines()):
            errors.append(f"{prefix}: generator line {generator_line} is outside the source blob")
        if not generator_path.is_file():
            errors.append(f"{prefix}: current generator {generator_path} is missing")
            continue
        generator_sha = sha256_bytes(generator_blob)
        if sha256_file(generator_path) != generator_sha:
            errors.append(f"{prefix}: current generator differs from recorded source blob")

        if entry.get("source_dirty_at_generation") is not False:
            errors.append(f"{prefix}: source_dirty_at_generation must be false")
        if entry.get("source_dirty_paths") != []:
            errors.append(f"{prefix}: source_dirty_paths must be an empty list")
        if entry.get("label") != "ILLUSTRATION_NOT_EVIDENCE":
            errors.append(f"{prefix}: required pre-M3 figure label is missing")

        for path, field in (
            (fig_path, "sha256_png"),
            (series_path, "sha256_csv"),
        ):
            expected = entry.get(field)
            if not path.is_file():
                errors.append(f"{prefix}: missing artifact {path}")
                continue
            actual = sha256_file(path)
            if actual != expected:
                errors.append(f"{prefix}: {field} does not match working artifact {path}")
            committed = tracked_at_head(path)
            if committed is None:
                errors.append(f"{prefix}: artifact {path} is not committed at HEAD")
            elif sha256_bytes(committed) != expected:
                errors.append(f"{prefix}: {field} does not match committed HEAD blob {path}")

        provenance_path = Path("provenance") / f"{fig_path.stem}.json"
        try:
            provenance = json.loads(provenance_path.read_text(encoding="utf-8"))
        except (FileNotFoundError, json.JSONDecodeError) as exc:
            errors.append(f"{prefix}: invalid or missing sidecar {provenance_path}: {exc}")
            continue
        provenance_head = tracked_at_head(provenance_path)
        if provenance_head is None:
            errors.append(f"{prefix}: sidecar {provenance_path} is not committed at HEAD")
        elif provenance_head != provenance_path.read_bytes():
            errors.append(f"{prefix}: sidecar {provenance_path} differs from HEAD")

        if provenance.get("git_commit") != commit:
            errors.append(f"{prefix}: sidecar/source commit mismatch")
        if provenance.get("generator_sha256") != generator_sha:
            errors.append(f"{prefix}: sidecar generator hash mismatch")
        if provenance.get("env_lock_sha256") != lock_sha:
            errors.append(f"{prefix}: sidecar environment-lock hash mismatch")
        if provenance.get("source_dirty") is not False:
            errors.append(f"{prefix}: sidecar source_dirty must be false")
        if provenance.get("source_dirty_paths") != []:
            errors.append(f"{prefix}: sidecar source_dirty_paths must be empty")
        if provenance.get("deterministic") is not True:
            errors.append(f"{prefix}: deterministic must be true")
        if provenance.get("rng_spec") is not None or provenance.get("seed_band") is not None:
            errors.append(f"{prefix}: pre-M3 deterministic artifact must not carry seeds")
        if provenance.get("terminal_token") is not None:
            errors.append(f"{prefix}: correction artifact must not declare an M0 terminal")
        for field in required_runtime:
            if field not in provenance or provenance[field] in (None, "", {}):
                errors.append(f"{prefix}: missing runtime field {field}")

        started = parse_utc(provenance.get("utc_start"), "utc_start", errors, prefix)
        ended = parse_utc(provenance.get("utc_end"), "utc_end", errors, prefix)
        if started is not None and ended is not None and ended < started:
            errors.append(f"{prefix}: utc_end precedes utc_start")

        figures = provenance.get("figures")
        if not isinstance(figures, list) or len(figures) != 1:
            errors.append(f"{prefix}: sidecar must declare exactly one figure record")
        else:
            record = figures[0]
            expected_record = {
                "path": fig_name,
                "sha256": entry.get("sha256_png"),
                "series": series_path.as_posix(),
                "series_sha256": entry.get("sha256_csv"),
            }
            if record != expected_record:
                errors.append(f"{prefix}: sidecar figure record disagrees with MANIFEST")

    if errors:
        print("verify-provenance: FAIL")
        for error in errors:
            print(f"  - {error}")
        return 1
    print(
        f"verify-provenance: OK ({len(manifest)} entries; "
        "hashes, blobs, source-clean scope and sidecars verified)"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
