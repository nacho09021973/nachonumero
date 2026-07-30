#!/usr/bin/env python
"""M0 first committed artifact — the falsifier's two-family test (acta 001 §5, §9).

CHANNEL = order+number ; RHO_STATUS = KNOWN_FIXED_CONSTANT ; MILESTONE = M0
TERMINAL_TOKEN: none (pre-terminal artifact; ILLUSTRATION_NOT_EVIDENCE)

Deterministic numerical computation — no sprinkling, no seeds, no simulation.
For two masses M1 != M2 at fixed known rho, computes the Poisson mean
lambda = rho * Vol_g(D) and the H1 bound TV >= 1 - exp(-(sqrt(l)-sqrt(l'))^2/2)
in the two patch families whose opposite outcomes make the family choice
adjudicable (contrato_fundacional.md §3/M0):

  (a) fixed EF rectangle  — det g = -1 => Vol = coordinate area, mass-independent
      (Prop 3.4, nachocausal manuscript_limits_draft.md:517-523) => bound = 0;
  (b) fixed Kruskal box   — dA = (16 M^2 / w) e^{-w} dT dX with (w-1)e^w = X^2-T^2
      => Vol = 16 M^2 * I_box, I_box mass-independent (Prop 3.3, ibid.:507-515)
      => bound > 0.

Quadrature: midpoint rule on declared coarse/fine grids; Newton for w. A
fail-closed grid-convergence contract bounds the observed fine/coarse change.
This is deterministic numerical evaluation, not an exact integral and not
Monte Carlo. Poisson TV itself is evaluated by its exact one-crossing formula.
"""
import hashlib
import json
import math
import os
import platform
import subprocess
import sys
from datetime import datetime, timezone

# --- rule 6 / E7.v hard-fail environment gate (before pyplot import) ---------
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
import matplotlib.pyplot as plt  # noqa: E402  (after backend pin)
from matplotlib import ft2font  # noqa: E402

# --- declared parameters (frozen in this file; changing them is a new run) ----
RHO = 10.0
M_A, M_B = 1.0, 1.5
EF_V = (0.0, 2.0)          # fixed EF rectangle, v-extent
EF_R = (1.5, 2.5)          # fixed EF rectangle, r-extent
KR_X = (1.2, 2.2)          # fixed Kruskal box, X-extent (exterior: X^2-T^2 > 0)
KR_T = (-0.5, 0.5)         # fixed Kruskal box, T-extent
GRID_COARSE = 800          # midpoint convergence contract: coarse grid
GRID = 1600                # reported midpoint grid, GRID x GRID
QUADRATURE_DELTA_MAX = 1.0e-8
N_MAX_EF, N_MAX_KR = 45, 90

COLOR_A, COLOR_B = "#0072B2", "#D55E00"   # CVD-safe pair, validated (dataviz 6-checks PASS)

OUT_DIR = os.environ.get("M0_OUT_DIR", "figures")
VERIFY = os.environ.get("M0_VERIFY", "") == "1"
FIG = os.path.join(OUT_DIR, "m0_two_family_test.png")
CSV = os.path.join(OUT_DIR, "m0_two_family_test_series.csv")


def kruskal_w(s: float) -> float:
    """Solve (w-1) e^w = s for w (s > -1/e; here s > 0 => w > 1). Newton."""
    w = 1.0 + math.log1p(max(s, 0.0))
    for _ in range(60):
        f = (w - 1.0) * math.exp(w) - s
        w_new = w - f / (w * math.exp(w))
        if abs(w_new - w) < 1e-14:
            return w_new
        w = w_new
    return w


def kruskal_ibox(grid: int) -> float:
    """I_box = ∫∫ e^{-w}/w dX dT over the fixed box, midpoint rule."""
    xs = np.linspace(KR_X[0], KR_X[1], grid + 1)
    ts = np.linspace(KR_T[0], KR_T[1], grid + 1)
    xm = 0.5 * (xs[:-1] + xs[1:])
    tm = 0.5 * (ts[:-1] + ts[1:])
    dx = (KR_X[1] - KR_X[0]) / grid
    dt = (KR_T[1] - KR_T[0]) / grid
    total = 0.0
    for t in tm:
        s_row = xm * xm - t * t
        total += sum(math.exp(-w) / w for w in (kruskal_w(s) for s in s_row))
    return total * dx * dt


def poisson_pmf(lam: float, n_max: int):
    ns = np.arange(n_max + 1)
    logp = ns * math.log(lam) - lam - np.array([math.lgamma(n + 1) for n in ns])
    return ns, np.exp(logp)


def bhattacharyya_tv_lower(lam1: float, lam2: float) -> float:
    return 1.0 - math.exp(-0.5 * (math.sqrt(lam1) - math.sqrt(lam2)) ** 2)


def poisson_tv_exact(lam1: float, lam2: float) -> float:
    """Exact Poisson TV formula, evaluated in floating point.

    The likelihood ratio crosses one once. If 0 < lo < hi, the maximizing
    event is {0, ..., floor((hi-lo)/log(hi/lo))}.
    """
    if lam1 < 0 or lam2 < 0:
        raise ValueError("Poisson means must be non-negative")
    if lam1 == lam2:
        return 0.0
    lo, hi = sorted((lam1, lam2))
    if lo == 0.0:
        return 1.0 - math.exp(-hi)
    crossing = (hi - lo) / math.log(hi / lo)
    k = math.floor(crossing)
    p_lo = math.exp(-lo)
    p_hi = math.exp(-hi)
    cdf_diff = p_lo - p_hi
    for n in range(1, k + 1):
        p_lo *= lo / n
        p_hi *= hi / n
        cdf_diff += p_lo - p_hi
    return min(1.0, max(0.0, cdf_diff))


def poisson_tv_truncated_with_tail(lam1: float, lam2: float, n_max: int):
    """Return truncated TV and an analytic Chernoff bound for the omitted tail."""
    if lam1 < 0 or lam2 < 0:
        raise ValueError("Poisson means must be non-negative")
    cutoff = n_max + 1
    if cutoff <= max(lam1, lam2):
        raise ValueError("n_max must lie above both Poisson means for the tail certificate")

    def tail_upper(lam: float) -> float:
        if lam == 0.0:
            return 0.0
        # P(Poi(lam) >= cutoff) <= exp(-lam) * (e*lam/cutoff)^cutoff.
        return min(
            1.0,
            math.exp(-lam + cutoff * (1.0 + math.log(lam) - math.log(cutoff))),
        )

    p1 = math.exp(-lam1)
    p2 = math.exp(-lam2)
    abs_sum = abs(p1 - p2)
    for n in range(1, n_max + 1):
        p1 *= lam1 / n
        p2 *= lam2 / n
        abs_sum += abs(p1 - p2)
    tv_trunc = 0.5 * abs_sum
    tail_bound = 0.5 * (tail_upper(lam1) + tail_upper(lam2))
    return tv_trunc, tail_bound


def sha256(path: str) -> str:
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def source_git_state():
    """Return commit and dirtiness excluding the complete declared M0 output set."""
    generated = {
        "figures/MANIFEST.json",
        "figures/m0_two_family_test.png",
        "figures/m0_two_family_test_series.csv",
        "figures/m0_kruskal_uv_disambiguation.png",
        "figures/m0_kruskal_uv_disambiguation_series.csv",
        "provenance/m0_two_family_test.json",
        "provenance/m0_kruskal_uv_disambiguation.json",
    }
    commit = subprocess.run(
        ["git", "rev-parse", "HEAD"], capture_output=True, text=True, check=True
    ).stdout.strip()
    status = subprocess.run(
        ["git", "status", "--porcelain=v1"], capture_output=True, text=True, check=True
    ).stdout.splitlines()
    dirty_paths = []
    for line in status:
        path = line[3:]
        if " -> " in path:
            path = path.split(" -> ", 1)[1]
        if path not in generated:
            dirty_paths.append(path)
    return commit, bool(dirty_paths), dirty_paths


def main():
    started_utc = datetime.now(timezone.utc).isoformat()
    os.makedirs(OUT_DIR, exist_ok=True)

    # (a) fixed EF rectangle: Vol = coordinate area for every mass (Prop 3.4)
    vol_ef = (EF_V[1] - EF_V[0]) * (EF_R[1] - EF_R[0])
    lam_ef_a = lam_ef_b = RHO * vol_ef
    tv_lower_ef = bhattacharyya_tv_lower(lam_ef_a, lam_ef_b)
    tv_exact_ef = poisson_tv_exact(lam_ef_a, lam_ef_b)

    # (b) fixed Kruskal box: Vol = 16 M^2 * I_box (Prop 3.3)
    ibox_coarse = kruskal_ibox(GRID_COARSE)
    ibox = kruskal_ibox(GRID)
    quadrature_delta = abs(ibox - ibox_coarse)
    if quadrature_delta > QUADRATURE_DELTA_MAX:
        raise RuntimeError(
            f"Kruskal midpoint convergence failed: |I_{GRID}-I_{GRID_COARSE}|="
            f"{quadrature_delta:.12e} > {QUADRATURE_DELTA_MAX:.12e}"
        )
    lam_kr_a = RHO * 16.0 * M_A**2 * ibox
    lam_kr_b = RHO * 16.0 * M_B**2 * ibox
    tv_lower_kr = bhattacharyya_tv_lower(lam_kr_a, lam_kr_b)
    tv_exact_kr = poisson_tv_exact(lam_kr_a, lam_kr_b)

    print(f"EF  rectangle : Vol(M={M_A}) = Vol(M={M_B}) = {vol_ef:.12e}")
    print(f"EF  lambdas   : {lam_ef_a:.12e} , {lam_ef_b:.12e}   "
          f"BH_lower = {tv_lower_ef:.12e}  TV_exact = {tv_exact_ef:.12e}")
    print(f"KR  I_box     : {ibox:.12e}  coarse={ibox_coarse:.12e}  "
          f"grid_delta={quadrature_delta:.12e}")
    print(f"KR  volumes   : {16*M_A**2*ibox:.12e} , {16*M_B**2*ibox:.12e}")
    print(f"KR  lambdas   : {lam_kr_a:.12e} , {lam_kr_b:.12e}   "
          f"BH_lower = {tv_lower_kr:.12e}  TV_exact = {tv_exact_kr:.12e}")

    # --- series file (primary auditable artefact, E7.iii) --------------------
    with open(CSV, "w") as fh:
        fh.write("# m0_two_family_test_series — generator: scripts/m0_two_family_test.py\n")
        fh.write(f"# RHO={RHO} M_A={M_A} M_B={M_B} GRID_COARSE={GRID_COARSE} GRID={GRID}\n")
        fh.write(f"# quadrature_contract: abs(I_GRID-I_COARSE)={quadrature_delta:.12e} "
                 f"<= {QUADRATURE_DELTA_MAX:.12e}; deterministic sensitivity, not a rigorous integral-error bound\n")
        fh.write(f"# EF: Vol={vol_ef:.12e} lam_A={lam_ef_a:.12e} lam_B={lam_ef_b:.12e} "
                 f"BH_TV_lower={tv_lower_ef:.12e} Poisson_TV_exact={tv_exact_ef:.12e}\n")
        fh.write(f"# KR: I_box_fine={ibox:.12e} I_box_coarse={ibox_coarse:.12e} "
                 f"lam_A={lam_kr_a:.12e} lam_B={lam_kr_b:.12e} "
                 f"BH_TV_lower={tv_lower_kr:.12e} Poisson_TV_exact={tv_exact_kr:.12e}\n")
        fh.write("family,M,lam,n,pmf\n")
        for fam, lam, m, nmax in (("EF", lam_ef_a, M_A, N_MAX_EF), ("EF", lam_ef_b, M_B, N_MAX_EF),
                                  ("KR", lam_kr_a, M_A, N_MAX_KR), ("KR", lam_kr_b, M_B, N_MAX_KR)):
            ns, pmf = poisson_pmf(lam, nmax)
            for n, p in zip(ns, pmf):
                fh.write(f"{fam},{m},{lam:.12e},{n},{p:.12e}\n")

    # --- figure (rendering of the series file, E7.ii/iii) --------------------
    fig, axes = plt.subplots(1, 2, figsize=(13, 5.6), sharey=False)
    for ax in axes:
        ax.grid(True, alpha=0.25, linewidth=0.6)
        ax.spines[["top", "right"]].set_visible(False)
        ax.set_xlabel("N")
        ax.set_ylabel("P(N = n)  —  marginal de cardinalidad únicamente")

    tv_label = "TV(N)"  # exact Poisson marginal TV via the one-crossing formula

    ns, p = poisson_pmf(lam_ef_a, N_MAX_EF)
    axes[0].plot(ns, p, color=COLOR_A, lw=1.8, label=f"M = {M_A}")
    axes[0].plot(ns, p, color=COLOR_B, lw=1.8, ls=(0, (4, 3)), label=f"M = {M_B} (idéntica)")
    axes[0].set_title(f"Rectángulo EF fijo — λ = {lam_ef_a:.1f} para ambas masas\n"
                      f"{tv_label} = {tv_exact_ef:.3f} — sin conclusión sobre el canal completo",
                      fontsize=10)
    axes[0].legend(frameon=False, fontsize=9)

    ns_a, p_a = poisson_pmf(lam_kr_a, N_MAX_KR)
    ns_b, p_b = poisson_pmf(lam_kr_b, N_MAX_KR)
    axes[1].plot(ns_a, p_a, color=COLOR_A, lw=1.8, label=f"M = {M_A}  (λ = {lam_kr_a:.1f})")
    axes[1].plot(ns_b, p_b, color=COLOR_B, lw=1.8, label=f"M = {M_B}  (λ = {lam_kr_b:.1f})")
    axes[1].set_title(f"Caja de Kruskal fija — Vol ∝ 16M²\n"
                      f"{tv_label} = {tv_exact_kr:.3f}  ⇒  TV(order+number) ≥ {tv_exact_kr:.3f}",
                      fontsize=10)
    axes[1].legend(frameon=False, fontsize=9)

    fig.suptitle("Misma H1, dos familias, terminales opuestos — por qué la familia se congela en el acta M0\n"
                 f"TV(N)=0 (izq.) no acota el canal completo; TV(N)={tv_exact_kr:.3f} (der.) sí, por procesamiento de datos",
                 fontsize=12)
    fig.text(
        0.5,
        0.012,
        "ILLUSTRATION_NOT_EVIDENCE — determinista, sin semillas; TV Poisson exacta por "
        f"fórmula de cruce; cota Bhattacharyya derecha={tv_lower_kr:.3f}.\n"
        "La marginal N no agota el canal; el orden podría separar la izquierda "
        f"(Prop. 3.4: suelo ~1/n, abierto); ρ={RHO}; generador: scripts/m0_two_family_test.py",
        ha="center",
        va="bottom",
        fontsize=7.5,
        color="#666666",
        linespacing=1.25,
    )
    fig.tight_layout(rect=(0, 0.085, 1, 0.99))
    fig.savefig(FIG, dpi=200, metadata={"Software": None})
    plt.close(fig)

    # --- MANIFEST + provenance (skipped under verify-regeneration) -----------
    if not VERIFY:
        try:
            commit, source_dirty, source_dirty_paths = source_git_state()
        except Exception:
            commit, source_dirty, source_dirty_paths = "UNKNOWN", True, ["UNKNOWN"]
        manifest_path = os.path.join("figures", "MANIFEST.json")
        manifest = {}
        if os.path.exists(manifest_path) and os.path.getsize(manifest_path) > 0:
            manifest = json.load(open(manifest_path))
        manifest["figures/m0_two_family_test.png"] = {
            "generator": "scripts/m0_two_family_test.py:1",
            "series": "figures/m0_two_family_test_series.csv",
            "sha256_png": sha256(FIG),
            "sha256_csv": sha256(CSV),
            "label": "ILLUSTRATION_NOT_EVIDENCE",
            "git_commit_at_generation": commit,
            "source_dirty_at_generation": source_dirty,
            "source_dirty_paths": source_dirty_paths,
        }
        with open(manifest_path, "w") as fh:
            json.dump(manifest, fh, indent=2, sort_keys=True)
            fh.write("\n")
        ended_utc = datetime.now(timezone.utc).isoformat()
        prov = {
            "channel": "order+number", "rho_status": "KNOWN_FIXED_CONSTANT",
            "milestone": "M0", "terminal_token": None,
            "deterministic": True, "rng_spec": None, "seed_band": None,
            "python": sys.version.split()[0], "numpy": np.__version__,
            "matplotlib": mpl.__version__, "backend": "Agg",
            "freetype": ft2font.__freetype_version__,
            "interpreter": os.path.realpath(sys.executable),
            "platform": platform.platform(),
            "uname": platform.uname()._asdict(),
            "env_lock_sha256": sha256("env/pip-freeze.lock"),
            "generator_sha256": sha256(__file__),
            "git_commit": commit,
            "source_dirty": source_dirty,
            "source_dirty_paths": source_dirty_paths,
            "utc_start": started_utc,
            "utc_end": ended_utc,
            "utc": ended_utc,
            "params": {"RHO": RHO, "M_A": M_A, "M_B": M_B, "EF_V": EF_V, "EF_R": EF_R,
                       "KR_X": KR_X, "KR_T": KR_T, "GRID_COARSE": GRID_COARSE,
                       "GRID": GRID, "QUADRATURE_DELTA_MAX": QUADRATURE_DELTA_MAX},
            "results": {"vol_ef": vol_ef, "I_box_fine": ibox, "I_box_coarse": ibox_coarse,
                        "quadrature_grid_delta": quadrature_delta,
                        "lam_ef": [lam_ef_a, lam_ef_b],
                        "bhattacharyya_tv_lower_ef": tv_lower_ef,
                        "poisson_tv_exact_ef": tv_exact_ef,
                        "lam_kr": [lam_kr_a, lam_kr_b],
                        "bhattacharyya_tv_lower_kr": tv_lower_kr,
                        "poisson_tv_exact_kr": tv_exact_kr},
            "figures": [{"path": FIG, "sha256": sha256(FIG),
                         "series": CSV, "series_sha256": sha256(CSV)}],
        }
        os.makedirs("provenance", exist_ok=True)
        with open("provenance/m0_two_family_test.json", "w") as fh:
            json.dump(prov, fh, indent=2, sort_keys=True)
            fh.write("\n")
    print(f"wrote {FIG}\nwrote {CSV}")


if __name__ == "__main__":
    main()
