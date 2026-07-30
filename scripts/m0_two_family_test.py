#!/usr/bin/env python
"""M0 first committed artifact — the falsifier's two-family test (acta 001 §5, §9).

CHANNEL = order+number ; RHO_STATUS = KNOWN_FIXED_CONSTANT ; MILESTONE = M0
TERMINAL_TOKEN: none (pre-terminal artifact; ILLUSTRATION_NOT_EVIDENCE)

Deterministic exact computation — no sprinkling, no seeds, no simulation.
For two masses M1 != M2 at fixed known rho, computes the Poisson mean
lambda = rho * Vol_g(D) and the H1 bound TV >= 1 - exp(-(sqrt(l)-sqrt(l'))^2/2)
in the two patch families whose opposite outcomes make the family choice
adjudicable (contrato_fundacional.md §3/M0):

  (a) fixed EF rectangle  — det g = -1 => Vol = coordinate area, mass-independent
      (Prop 3.4, nachocausal manuscript_limits_draft.md:517-523) => bound = 0;
  (b) fixed Kruskal box   — dA = (16 M^2 / w) e^{-w} dT dX with (w-1)e^w = X^2-T^2
      => Vol = 16 M^2 * I_box, I_box mass-independent (Prop 3.3, ibid.:507-515)
      => bound > 0.

Quadrature: midpoint rule on a declared fixed grid; Newton for w. Both are
deterministic numerical evaluation, not Monte Carlo.
"""
import hashlib
import json
import math
import os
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

# --- declared parameters (frozen in this file; changing them is a new run) ----
RHO = 10.0
M_A, M_B = 1.0, 1.5
EF_V = (0.0, 2.0)          # fixed EF rectangle, v-extent
EF_R = (1.5, 2.5)          # fixed EF rectangle, r-extent
KR_X = (1.2, 2.2)          # fixed Kruskal box, X-extent (exterior: X^2-T^2 > 0)
KR_T = (-0.5, 0.5)         # fixed Kruskal box, T-extent
GRID = 800                 # midpoint quadrature, GRID x GRID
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


def kruskal_ibox() -> float:
    """I_box = ∫∫ e^{-w}/w dX dT over the fixed box, midpoint rule."""
    xs = np.linspace(KR_X[0], KR_X[1], GRID + 1)
    ts = np.linspace(KR_T[0], KR_T[1], GRID + 1)
    xm = 0.5 * (xs[:-1] + xs[1:])
    tm = 0.5 * (ts[:-1] + ts[1:])
    dx = (KR_X[1] - KR_X[0]) / GRID
    dt = (KR_T[1] - KR_T[0]) / GRID
    total = 0.0
    for t in tm:
        s_row = xm * xm - t * t
        total += sum(math.exp(-w) / w for w in (kruskal_w(s) for s in s_row))
    return total * dx * dt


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

    # (a) fixed EF rectangle: Vol = coordinate area for every mass (Prop 3.4)
    vol_ef = (EF_V[1] - EF_V[0]) * (EF_R[1] - EF_R[0])
    lam_ef_a = lam_ef_b = RHO * vol_ef
    tv_ef = tv_lower(lam_ef_a, lam_ef_b)

    # (b) fixed Kruskal box: Vol = 16 M^2 * I_box (Prop 3.3)
    ibox = kruskal_ibox()
    lam_kr_a = RHO * 16.0 * M_A**2 * ibox
    lam_kr_b = RHO * 16.0 * M_B**2 * ibox
    tv_kr = tv_lower(lam_kr_a, lam_kr_b)

    print(f"EF  rectangle : Vol(M={M_A}) = Vol(M={M_B}) = {vol_ef:.12e}")
    print(f"EF  lambdas   : {lam_ef_a:.12e} , {lam_ef_b:.12e}   TV_lower = {tv_ef:.12e}")
    print(f"KR  I_box     : {ibox:.12e}")
    print(f"KR  volumes   : {16*M_A**2*ibox:.12e} , {16*M_B**2*ibox:.12e}")
    print(f"KR  lambdas   : {lam_kr_a:.12e} , {lam_kr_b:.12e}   TV_lower = {tv_kr:.12e}")

    # --- series file (primary auditable artefact, E7.iii) --------------------
    with open(CSV, "w") as fh:
        fh.write("# m0_two_family_test_series — generator: scripts/m0_two_family_test.py\n")
        fh.write(f"# RHO={RHO} M_A={M_A} M_B={M_B} GRID={GRID}\n")
        fh.write(f"# EF: Vol={vol_ef:.12e} lam_A={lam_ef_a:.12e} lam_B={lam_ef_b:.12e} TV_lower={tv_ef:.12e}\n")
        fh.write(f"# KR: I_box={ibox:.12e} lam_A={lam_kr_a:.12e} lam_B={lam_kr_b:.12e} TV_lower={tv_kr:.12e}\n")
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

    tv_label = "TV(N)"  # short form in-panel; full notation given in the caption below

    ns, p = poisson_pmf(lam_ef_a, N_MAX_EF)
    axes[0].plot(ns, p, color=COLOR_A, lw=1.8, label=f"M = {M_A}")
    axes[0].plot(ns, p, color=COLOR_B, lw=1.8, ls=(0, (4, 3)), label=f"M = {M_B} (idéntica)")
    axes[0].set_title(f"Rectángulo EF fijo — λ = {lam_ef_a:.1f} para ambas masas\n"
                      f"{tv_label} = {tv_ef:.3f} — sin conclusión sobre el canal completo",
                      fontsize=10)
    axes[0].legend(frameon=False, fontsize=9)

    ns_a, p_a = poisson_pmf(lam_kr_a, N_MAX_KR)
    ns_b, p_b = poisson_pmf(lam_kr_b, N_MAX_KR)
    axes[1].plot(ns_a, p_a, color=COLOR_A, lw=1.8, label=f"M = {M_A}  (λ = {lam_kr_a:.1f})")
    axes[1].plot(ns_b, p_b, color=COLOR_B, lw=1.8, label=f"M = {M_B}  (λ = {lam_kr_b:.1f})")
    axes[1].set_title(f"Caja de Kruskal fija — Vol ∝ 16M²\n"
                      f"{tv_label} ≥ {tv_kr:.3f}  ⇒  TV(order+number) ≥ {tv_kr:.3f}",
                      fontsize=10)
    axes[1].legend(frameon=False, fontsize=9)

    fig.suptitle("Misma H1, dos familias, terminales opuestos — por qué la familia se congela en el acta M0\n"
                 "TV(N)=0 (izq.) no acota el canal completo; TV(N)≥0.932 (der.) sí, por procesamiento de datos",
                 fontsize=12)
    fig.text(0.5, 0.005,
             f"ILLUSTRATION_NOT_EVIDENCE — determinista, sin semillas; TV(N) = TV(ℒ(N|M={M_A}),ℒ(N|M={M_B})); "
             "orden aún podría separar la izquierda (Prop. 3.4: suelo ~1/n, abierto); "
             f"ρ = {RHO}; generador: scripts/m0_two_family_test.py",
             ha="center", fontsize=8, color="#666666")
    fig.tight_layout(rect=(0, 0.035, 1, 0.99))
    fig.savefig(FIG, dpi=200, metadata={"Software": None})
    plt.close(fig)

    # --- MANIFEST + provenance (skipped under verify-regeneration) -----------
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
        manifest["figures/m0_two_family_test.png"] = {
            "generator": "scripts/m0_two_family_test.py",
            "series": "figures/m0_two_family_test_series.csv",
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
            "params": {"RHO": RHO, "M_A": M_A, "M_B": M_B, "EF_V": EF_V, "EF_R": EF_R,
                       "KR_X": KR_X, "KR_T": KR_T, "GRID": GRID},
            "results": {"vol_ef": vol_ef, "I_box": ibox,
                        "lam_ef": [lam_ef_a, lam_ef_b], "tv_lower_ef": tv_ef,
                        "lam_kr": [lam_kr_a, lam_kr_b], "tv_lower_kr": tv_kr},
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
