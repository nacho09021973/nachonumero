#!/usr/bin/env python
"""M0 falsifier's minimal falsification test (acta 002 §5/§9): disambiguate the
"fixed Kruskal box" ambiguity found across the M0 dossier.

CHANNEL = order+number ; RHO_STATUS = KNOWN_FIXED_CONSTANT ; MILESTONE = M0
TERMINAL_TOKEN: none (pre-terminal artifact; ILLUSTRATION_NOT_EVIDENCE)

Three distinct objects were called "the fixed Kruskal box" in the acta-002 dossier:
  (i)   scripts/m0_two_family_test.py's committed (T,X)-box  — NOT causally convex
        (timelike X=const face), already sealed with TV_lower=0.9321649393198709;
  (ii)  op12_tv_zero_3p1.md's co-scaled, dimensionless (U,V)-box (Theorem-A-in-disguise,
        order-sterile by construction);
  (iii) a fixed-NUMERIC (U,V)-box — causally convex (proved independently by two
        acta-002 wave-1 roles: axis-aligned null-coordinate boxes x full S^2 are
        causally convex wherever the double-null metric function F>0).

This script computes object (iii) exactly (deterministic quadrature, no seeds, no
simulation) and diffs it against the already-committed object (i), to give the
chart-naming ambiguity a number instead of leaving it as prose. It also checks
finiteness of the integrand near U=0 and near V=0 (the bifurcation/horizon locus),
as the falsifier's minimal test explicitly required.

Convention: Kruskal (T,X) with s = X^2 - T^2, (w-1)e^w = s, dA = e^{-w}/w dT dX,
Vol = 16 M^2 * I_box(T,X) -- identical convention to m0_two_family_test.py.
Null coordinates U = T - X, V = T + X (T=(U+V)/2, X=(V-U)/2), Jacobian
|d(T,X)/d(U,V)| = 1/2, so s = -U*V and Vol = 8 M^2 * I_box(U,V) with
I_box(U,V) = int int e^{-w(s)}/w(s) dU dV.
"""
import hashlib
import json
import math
import os
import subprocess
import sys
from datetime import datetime, timezone


def assert_environment():
    import numpy
    if numpy.__version__ != "1.26.4":
        raise RuntimeError(f"numpy {numpy.__version__} != pinned 1.26.4")
    import matplotlib
    if matplotlib.__version__ != "3.10.8":
        raise RuntimeError(f"matplotlib {matplotlib.__version__} != pinned 3.10.8")
    matplotlib.use("Agg")
    return numpy, matplotlib


np, mpl = assert_environment()
import matplotlib.pyplot as plt  # noqa: E402

# --- declared parameters (must match m0_two_family_test.py's RHO/M_A/M_B) -----
RHO = 10.0
M_A, M_B = 1.0, 1.5
# committed (T,X) box, reproduced from m0_two_family_test.py for the diff
TX_X, TX_T = (1.2, 2.2), (-0.5, 0.5)
TX_TV_LOWER_SEALED = 0.9321649393198709  # sealed value, figures/m0_two_family_test_series.csv

# NEW fixed-numeric null (U,V) box. Both edges approach 0 (U->0-, V->0+) to
# exercise the finiteness check the falsifier's test explicitly required.
UV_U, UV_V = (-1.0, -0.05), (0.05, 1.0)
GRID = 800

COLOR_A, COLOR_B = "#0072B2", "#D55E00"

OUT_DIR = os.environ.get("M0_OUT_DIR", "figures")
VERIFY = os.environ.get("M0_VERIFY", "") == "1"
FIG = os.path.join(OUT_DIR, "m0_kruskal_uv_disambiguation.png")
CSV = os.path.join(OUT_DIR, "m0_kruskal_uv_disambiguation_series.csv")


def kruskal_w(s: float) -> float:
    w = 1.0 + math.log1p(max(s, 0.0))
    for _ in range(60):
        f = (w - 1.0) * math.exp(w) - s
        w_new = w - f / (w * math.exp(w))
        if abs(w_new - w) < 1e-14:
            return w_new
        w = w_new
    return w


def integrate_box(coord1_range, coord2_range, s_of):
    """Midpoint quadrature of e^{-w(s)}/w(s) over a rectangle, s given by s_of(c1,c2)."""
    c1 = np.linspace(coord1_range[0], coord1_range[1], GRID + 1)
    c2 = np.linspace(coord2_range[0], coord2_range[1], GRID + 1)
    c1m = 0.5 * (c1[:-1] + c1[1:])
    c2m = 0.5 * (c2[:-1] + c2[1:])
    d1 = (coord1_range[1] - coord1_range[0]) / GRID
    d2 = (coord2_range[1] - coord2_range[0]) / GRID
    total = 0.0
    finite_check = True
    for a in c1m:
        for b in c2m:
            s = s_of(a, b)
            w = kruskal_w(s)
            val = math.exp(-w) / w
            if not math.isfinite(val):
                finite_check = False
            total += val
    return total * d1 * d2, finite_check


def poisson_pmf(lam: float, n_max: int):
    ns = np.arange(n_max + 1)
    logp = ns * math.log(lam) - lam - np.array([math.lgamma(n + 1) for n in ns])
    return ns, np.exp(logp)


def tv_lower(lam1: float, lam2: float) -> float:
    return 1.0 - math.exp(-0.5 * (math.sqrt(lam1) - math.sqrt(lam2)) ** 2)


def sha256(path: str) -> str:
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def main():
    os.makedirs(OUT_DIR, exist_ok=True)

    # --- object (i): committed (T,X) box, reproduced for the diff ------------
    i_tx, tx_finite = integrate_box(TX_X, TX_T, lambda x, t: x * x - t * t)
    vol_tx_a, vol_tx_b = 16.0 * M_A**2 * i_tx, 16.0 * M_B**2 * i_tx
    lam_tx_a, lam_tx_b = RHO * vol_tx_a, RHO * vol_tx_b
    tv_tx = tv_lower(lam_tx_a, lam_tx_b)

    # --- object (iii): NEW fixed-numeric null (U,V) box -----------------------
    i_uv, uv_finite = integrate_box(UV_U, UV_V, lambda u, v: -u * v)
    vol_uv_a, vol_uv_b = 8.0 * M_A**2 * i_uv, 8.0 * M_B**2 * i_uv
    lam_uv_a, lam_uv_b = RHO * vol_uv_a, RHO * vol_uv_b
    tv_uv = tv_lower(lam_uv_a, lam_uv_b)

    # explicit finiteness spot-checks near U=0 and near V=0 (falsifier's ask)
    s_near_v0 = -UV_U[0] * 1e-6          # V -> 0+
    s_near_u0 = 1e-6 * UV_V[1]           # U -> 0-
    w_near_v0, w_near_u0 = kruskal_w(s_near_v0), kruskal_w(s_near_u0)
    val_near_v0 = math.exp(-w_near_v0) / w_near_v0
    val_near_u0 = math.exp(-w_near_u0) / w_near_u0
    spot_finite = math.isfinite(val_near_v0) and math.isfinite(val_near_u0)

    print(f"(T,X) box [committed]: I_box={i_tx:.12e}  TV_lower={tv_tx:.12e}  "
          f"(sealed value {TX_TV_LOWER_SEALED:.12e}, match={math.isclose(tv_tx, TX_TV_LOWER_SEALED, rel_tol=1e-9)})")
    print(f"(U,V) box [new, causally convex]: I_box={i_uv:.12e}  TV_lower={tv_uv:.12e}")
    print(f"Diff |TV_tx - TV_uv| = {abs(tv_tx - tv_uv):.12e}  -> two genuinely different regions")
    print(f"Finiteness near V->0: e^-w/w = {val_near_v0:.6e} (finite={math.isfinite(val_near_v0)})")
    print(f"Finiteness near U->0: e^-w/w = {val_near_u0:.6e} (finite={math.isfinite(val_near_u0)})")
    print(f"Quadrature-grid finiteness (all GRID^2 points): (T,X) box={tx_finite}, (U,V) box={uv_finite}")
    print(f"All finiteness checks pass: {spot_finite and tx_finite and uv_finite}")

    # N_max must clear both lambdas' decay tail; peak ~ lambda, lambda_B ~ 48-51
    # (acta-002 follow-up: the original N_max=45 truncated the M_B curves before
    # their peak — a real, misleading figure defect, not a style choice).
    N_MAX = 100

    with open(CSV, "w") as fh:
        fh.write("# m0_kruskal_uv_disambiguation_series — generator: scripts/m0_kruskal_uv_disambiguation.py\n")
        fh.write(f"# RHO={RHO} M_A={M_A} M_B={M_B} GRID={GRID} N_MAX={N_MAX}\n")
        fh.write(f"# TX_box: X={TX_X} T={TX_T} I_box={i_tx:.12e} TV_lower={tv_tx:.12e} causally_convex=False\n")
        fh.write(f"# UV_box: U={UV_U} V={UV_V} I_box={i_uv:.12e} TV_lower={tv_uv:.12e} causally_convex=True\n")
        fh.write(f"# finiteness_near_V0={val_near_v0:.12e} finiteness_near_U0={val_near_u0:.12e}\n")
        fh.write("# TV_lower reported below is TV(L(N|M=M_A), L(N|M=M_B)) -- the N-MARGINAL only.\n")
        fh.write("# This figure never plots or bounds the joint/poset TV; order is not shown.\n")
        fh.write("box,M,lam,n,pmf\n")
        for box, lam, m in (("TX", lam_tx_a, M_A), ("TX", lam_tx_b, M_B),
                            ("UV", lam_uv_a, M_A), ("UV", lam_uv_b, M_B)):
            ns, pmf = poisson_pmf(lam, N_MAX)
            for n, p in zip(ns, pmf):
                fh.write(f"{box},{m},{lam:.12e},{n},{p:.12e}\n")

    fig, axes = plt.subplots(1, 2, figsize=(11, 4.8))
    for ax in axes:
        ax.grid(True, alpha=0.25, linewidth=0.6)
        ax.spines[["top", "right"]].set_visible(False)
        ax.set_xlabel("N")
        ax.set_ylabel("P(N = n)  —  marginal de cardinalidad únicamente")

    tv_label = "TV(ℒ(N|M={:.1f}), ℒ(N|M={:.1f}))".format(M_A, M_B)

    ns_a, p_a = poisson_pmf(lam_tx_a, N_MAX)
    ns_b, p_b = poisson_pmf(lam_tx_b, N_MAX)
    axes[0].plot(ns_a, p_a, color=COLOR_A, lw=1.8, label=f"M = {M_A}")
    axes[0].plot(ns_b, p_b, color=COLOR_B, lw=1.8, label=f"M = {M_B}")
    axes[0].set_title(f"(T,X) box — comprometido, NO convexo causalmente\n{tv_label} = {tv_tx:.3f}", fontsize=10)
    axes[0].legend(frameon=False, fontsize=9)

    ns_a, p_a = poisson_pmf(lam_uv_a, N_MAX)
    ns_b, p_b = poisson_pmf(lam_uv_b, N_MAX)
    axes[1].plot(ns_a, p_a, color=COLOR_A, lw=1.8, label=f"M = {M_A}")
    axes[1].plot(ns_b, p_b, color=COLOR_B, lw=1.8, label=f"M = {M_B}")
    axes[1].set_title(f"(U,V) box — NUEVO, SÍ convexo causalmente\n{tv_label} = {tv_uv:.3f}", fontsize=10)
    axes[1].legend(frameon=False, fontsize=9)

    fig.suptitle(f"La reparación de convexidad NO elimina la separación: {tv_tx:.3f} → {tv_uv:.3f}\n"
                 "Ambos paneles muestran solo la marginal de N — ninguno exhibe señal order-only",
                 fontsize=11)
    fig.text(0.5, 0.005,
             "ILLUSTRATION_NOT_EVIDENCE — cálculo determinista exacto (sin sprinkling, sin semillas); "
             "TV mostrada es la del canal N solo, no la del poset conjunto; "
             "generador: scripts/m0_kruskal_uv_disambiguation.py",
             ha="center", fontsize=7.5, color="#666666")
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    fig.savefig(FIG, dpi=200, metadata={"Software": None})
    plt.close(fig)

    if not VERIFY:
        try:
            commit = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True,
                                    text=True, check=True).stdout.strip()
            dirty = bool(subprocess.run(["git", "status", "--porcelain"], capture_output=True,
                                        text=True, check=True).stdout.strip())
        except Exception:
            commit, dirty = "UNKNOWN", True
        manifest_path = os.path.join("figures", "MANIFEST.json")
        manifest = {}
        if os.path.exists(manifest_path) and os.path.getsize(manifest_path) > 0:
            manifest = json.load(open(manifest_path))
        manifest["figures/m0_kruskal_uv_disambiguation.png"] = {
            "generator": "scripts/m0_kruskal_uv_disambiguation.py:1",
            "series": "figures/m0_kruskal_uv_disambiguation_series.csv",
            "sha256_png": sha256(FIG),
            "sha256_csv": sha256(CSV),
            "label": "ILLUSTRATION_NOT_EVIDENCE",
            "git_commit_at_generation": commit,
            "dirty_at_generation": dirty,
        }
        with open(manifest_path, "w") as fh:
            json.dump(manifest, fh, indent=2, sort_keys=True)
            fh.write("\n")
        prov = {
            "channel": "order+number", "rho_status": "KNOWN_FIXED_CONSTANT",
            "milestone": "M0", "terminal_token": None,
            "deterministic": True, "rng_spec": None, "seed_band": None,
            "python": sys.version.split()[0], "numpy": np.__version__,
            "matplotlib": mpl.__version__, "backend": "Agg",
            "interpreter": os.path.realpath(sys.executable),
            "git_commit": commit, "dirty": dirty,
            "utc": datetime.now(timezone.utc).isoformat(),
            "purpose": "falsifier minimal falsification test, acta 002 SS5/SS9: "
                       "disambiguate 'fixed Kruskal box' across three non-identical objects",
            "params": {"RHO": RHO, "M_A": M_A, "M_B": M_B, "TX_X": TX_X, "TX_T": TX_T,
                       "UV_U": UV_U, "UV_V": UV_V, "GRID": GRID},
            "results": {"i_box_tx": i_tx, "tv_lower_tx": tv_tx,
                        "i_box_uv": i_uv, "tv_lower_uv": tv_uv,
                        "diff": abs(tv_tx - tv_uv),
                        "finite_near_V0": val_near_v0, "finite_near_U0": val_near_u0,
                        "all_finite": spot_finite and tx_finite and uv_finite},
            "figures": [{"path": FIG, "sha256": sha256(FIG),
                         "series": CSV, "series_sha256": sha256(CSV)}],
        }
        os.makedirs("provenance", exist_ok=True)
        with open("provenance/m0_kruskal_uv_disambiguation.json", "w") as fh:
            json.dump(prov, fh, indent=2, sort_keys=True)
            fh.write("\n")
    print(f"wrote {FIG}\nwrote {CSV}")


if __name__ == "__main__":
    main()
