#!/usr/bin/env python3
"""Fail-closed semantic checks for the deterministic M0 artifacts.

These tests specifically prevent the acta-003 failure from recurring:
the Bhattacharyya expression is a lower bound, not exact Poisson TV, and an
exact-TV label must agree with a direct PMF sum up to a certified tail.
"""
from pathlib import Path
import math
import os
import re

import m0_kruskal_uv_disambiguation as uv
import m0_two_family_test as two


def check_poisson_contract(module, lam1: float, lam2: float, n_max: int = 160) -> None:
    lower = module.bhattacharyya_tv_lower(lam1, lam2)
    exact = module.poisson_tv_exact(lam1, lam2)
    truncated, tail = module.poisson_tv_truncated_with_tail(lam1, lam2, n_max)
    tol = 2.0e-14
    assert 0.0 <= lower <= exact + tol <= 1.0 + tol
    assert truncated - tol <= exact <= truncated + tail + tol


def direct_truncated_tv(lam1: float, lam2: float, n_max: int) -> float:
    p1 = math.exp(-lam1)
    p2 = math.exp(-lam2)
    total = abs(p1 - p2)
    for n in range(1, n_max + 1):
        p1 *= lam1 / n
        p2 *= lam2 / n
        total += abs(p1 - p2)
    return 0.5 * total


def chernoff_tail_upper(lam: float, n_max: int) -> float:
    cutoff = n_max + 1
    assert cutoff > lam
    if lam == 0.0:
        return 0.0
    return min(
        1.0,
        math.exp(-lam + cutoff * (1.0 + math.log(lam) - math.log(cutoff))),
    )


def read_header(path: Path) -> str:
    return "\n".join(path.read_text(encoding="utf-8").splitlines()[:10])


def header_number(header: str, key: str) -> float:
    match = re.search(rf"\b{re.escape(key)}=([0-9.eE+-]+)", header)
    assert match, f"missing {key}=... in CSV header"
    return float(match.group(1))


def main() -> int:
    for module in (two, uv):
        check_poisson_contract(module, 20.0, 20.0)
        check_poisson_contract(module, 21.525408788159087, 48.43216977335794)
        check_poisson_contract(module, 22.0, 51.0)

    # The two independent generator implementations must agree.
    pairs = ((0.0, 3.0), (1.5, 1.5), (7.0, 13.0), (21.5, 48.4))
    for lam1, lam2 in pairs:
        assert abs(two.poisson_tv_exact(lam1, lam2) - uv.poisson_tv_exact(lam1, lam2)) < 1e-15
        assert abs(
            two.bhattacharyya_tv_lower(lam1, lam2)
            - uv.bhattacharyya_tv_lower(lam1, lam2)
        ) < 1e-15

    dossier = Path("docs/m0_borrador.md").read_text(encoding="utf-8")
    forbidden = (
        "volúmenes exactos por cuadratura",
        "TV calculada sobre el soporte completo tras la corrección del eje",
    )
    for phrase in forbidden:
        assert phrase not in dossier, f"stale semantic overclaim remains: {phrase!r}"

    series_dir = Path(os.environ.get("M0_SERIES_DIR", "figures"))
    csv_paths = (
        series_dir / "m0_two_family_test_series.csv",
        series_dir / "m0_kruskal_uv_disambiguation_series.csv",
    )
    for path in csv_paths:
        header = read_header(path)
        assert "Poisson_TV_exact=" in header
        assert "BH_TV_lower=" in header

    # Reproduce the acta-003 falsifier on the actual committed (U,V) CSV.
    uv_header = read_header(csv_paths[1])
    uv_line = next(line for line in uv_header.splitlines() if line.startswith("# UV_box:"))
    lam_a = header_number(uv_line, "lam_A")
    lam_b = header_number(uv_line, "lam_B")
    displayed_exact = header_number(uv_line, "Poisson_TV_exact")
    displayed_lower = header_number(uv_line, "BH_TV_lower")
    n_max = 100
    truncated = direct_truncated_tv(lam_a, lam_b, n_max)
    tail = 0.5 * (
        chernoff_tail_upper(lam_a, n_max)
        + chernoff_tail_upper(lam_b, n_max)
    )
    assert truncated <= displayed_exact + 2.0e-12
    assert displayed_exact <= truncated + tail + 2.0e-12
    assert abs(displayed_exact - displayed_lower) > tail + 1.0e-3

    print("M0_SEMANTICS_TEST=PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
