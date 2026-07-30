# Comité Decision 001 — contrato-fundacional-freeze-adjudication

> Produced by `/comite`. The committee PROPOSES; the user AUTHORISES. The committee never executes
> a one-way or outward-facing action (the blind validation run, a commit/push, anything
> irreversible), never tunes a frozen threshold post-hoc, and never makes a reconstruction claim.
> Guardrails: `NO_RECONSTRUCTION_CLAIM`, `NO_POST_HOC_TUNING`, `NO_THRESHOLD_LOOSENING`,
> `NO_GROUND_TRUTH_LEAKAGE`, `RESPECT_SEAL_FREEZE`.
>
> First acta of the successor repository `~/nachonumero`. The standing committee discipline is
> inherited from `~/nachocausal` (`.claude/skills/comite/`, invoked read-only at nachocausal HEAD
> `bcd4633`); numbering restarts at 001 in this repo.

## 1. Decision question

¿Se congela el contrato fundacional del repositorio sucesor `~/nachonumero`
(`docs/contrato_fundacional_borrador.md`, commit `02fc034`) tal cual, se congela con enmiendas
concretas, o se devuelve a revisión? El contrato abre el canal `order+number` con ρ conocida (B1),
el contrato nuevo y separado que la nota de cierre de nachocausal dejó expresamente sin adjudicar.
Restricción del PI NO sujeta a voto: la regla 6 de visualización obligatoria (todo resultado se
entrega con su gráfica comprometida, generada por el mismo script determinista que produce los
números) queda impuesta; el comité puede refinar su implementación pero no eliminarla.

## 2. Verified state

Facts checked **this session** (2026-07-30), each with its command / file:line. Anything
unchecked is marked `[UNVERIFIED]`.

- `~/nachonumero`: branch `main`, commits `4f34c8f` (founding) + `02fc034` (visualization rule),
  working tree clean (`git log --oneline && git status --short --branch`). Files: `README.md`,
  `CLAUDE.md` (sha256 `53ca16c671a7f1a88aaa46c2ef1e2f6d3c79e6437b85184aa236d812528d6216`),
  `docs/contrato_fundacional_borrador.md` (sha256
  `1d1203aff9b748cc356e98b7ad87f918b7621a6e718c61a5df39f68d8de89edd`),
  `docs/herencia_nachocausal.md` (sha256
  `9bf4a5d27f443be7d3534791f9044519e981a468b19ebfdaac3278d1255b0671`), `dev/README.md`,
  `.gitignore`. NO code, NO data, NO seeds burned, NO `docs/comite/` prior to this acta, NO remote.
- `~/nachocausal`: HEAD `bcd4633` "docs: PI signs program closure, per comité 049 adjudication"
  (branch `agent/phase3-b2-decision-048`; `git rev-parse --abbrev-ref HEAD && git log --oneline -3`).
- Seal intact: `sha256sum nachocausal/thresholds.py` =
  `6e2c38881234cef48e859096b46f261cfa83ea8a2f6c955cc1dbc42537bfefd4`, matches
  `docs/preregistration_002.md:8` verbatim. Virgin band `[2,000,000–2,999,999]` unburned per
  closure note clause 4 (`docs/program_closure_note_2026-07-30.md:135-137`).
- Closure carve-out verified: `docs/program_closure_note_2026-07-30.md` item 2 of "Lo que este
  cierre NO adjudica" (read in full this session) declares order+number (B1) "física y lógicamente
  distinto… Abrirlo, si alguien lo decide, sería un contrato nuevo y separado"; "Alcance" clause 1
  (line 126) "el canal `order+number` (B1) queda expresamente fuera de esta cláusula".
- `docs/manuscript_limits_draft.md:271` defines `P^{order+number}_{g,ρ}`; line 1178 lists
  "Order+number with known ρ: separation of absolute mass — Open as **new program**" (verified
  with `sed -n '271p;1178p'`).
- Auditor gate: nachonumero contains no published numbers/results (prose-only founding commits);
  the ground built on (program closure) was adjudicated in `comite_decision_049` and PI-signed at
  `bcd4633`; seal re-verified this session. No `AUDIT_FAIL` exists; a fresh `/auditor` run was not
  required because no claimed numeric result is being built upon.

## 3. Dossier

Files and references the chair supplied to the committee:

- `/home/ignac/nachonumero/docs/contrato_fundacional_borrador.md` (the object under adjudication)
- `/home/ignac/nachonumero/docs/herencia_nachocausal.md` (inheritance ledger)
- `/home/ignac/nachonumero/CLAUDE.md`, `/home/ignac/nachonumero/README.md`, `dev/README.md`, `.gitignore`
- `/home/ignac/nachocausal/docs/program_closure_note_2026-07-30.md`
- `/home/ignac/nachocausal/docs/manuscript_limits_draft.md` (Lemma 2.1; Thms 3.1/3.2/3.8/3.9; Props 3.3/3.4; §7)
- `/home/ignac/nachocausal/docs/plan_operativo_15_julio_2026.md` (OP-1.2 :228-253; OP-1.3 :255-278)
- `/home/ignac/nachocausal/docs/claim_grammar.md` (:194-229, channel definitions and prohibited forms)
- `/home/ignac/nachocausal/research_program/models/first_witness_pair_candidates.md` (Remark A3, :107-112)
- `/home/ignac/nachocausal/nachocausal/thresholds.py` (sealed geometry precedent)
- `biblioteca/` at `/home/ignac/nachocausal/biblioteca/`: Surya LRR 2019 (`derived-md/Libro_basico.md`),
  Sorkin Dice08 (`derived-md/Sorkin_2008_Light_Links_and_Causal_Sets_Dice08.md`), Bombelli 1987 PhD,
  Eichhorn–Gamito–Stokes (`derived-md/Towards black-hole horizons and geodesic focusing in causal sets.md`)

## 4. Expert briefs (wave 1 — blind, parallel)

### Reproducibility engineer brief

**Stance: FREEZE WITH AMENDMENTS (all documentary; no execution step is proposed and none is needed).** The contract's method rules 1–5 are inherited verbatim and already operational; rule 6 is the only clause that creates *new mechanical obligations*, and as written it has no operational definition and is in direct conflict with the repo's own `.gitignore`. Amendments A1–A6 below are what the freeze must pin down for M0–M3 to be auditable.

- **Proposed artefact(s):**
  - `docs/contrato_fundacional.md` — the frozen object (drop `_borrador`; replace the DRAFT banner at `/home/ignac/nachonumero/docs/contrato_fundacional_borrador.md:3-6` with `ESTADO: CONGELADO`, freeze date, adjudicating brief path). Its `sha256` is recorded **in the committee brief**, not in itself (a file cannot contain its own hash) — precedent: the seal SHA lives in `docs/preregistration_002.md:8`, not in `thresholds.py`.
  - **A1 —** `docs/comite/comite_decision_001_contrato-fundacional-freeze.md`. Contract §6 (`:125`) conditions the freeze on "un acta de /comite favorable", but `/home/ignac/nachonumero` has **no `docs/comite/`, no `.claude/`, no `Makefile`, no `tests/`** (verified `ls`). The acta has nowhere to live and no gate to validate it (cf. `nachocausal/Makefile:41-48` `verify-comite` → `.claude/skills/comite/check_comite_brief.py`).
  - **A2 —** `docs/regla_figura.md` (or contract §4.6 appendix): the operational spec of rule 6 — the FIGURE CONTRACT. Minimum content: (i) figures live in a **non-ignored** path; (ii) every figure ships with the machine-readable series it plots (CSV/JSON, committed); (iii) `figures/MANIFEST.json` maps `figure → generator script path : line, git commit, sha256, provenance sidecar`; (iv) proof-illustration figures for M0–M2 carry a literal `ILLUSTRATION_NOT_EVIDENCE` label so a plot can never mature into a claim before the M3 gate (contract `:89`; `dev/README.md:6-8`).
  - **A3 —** `Makefile` (ported shape of `nachocausal/Makefile`): `verify-freeze` (sha256 of frozen docs vs the acta), `verify-figures` (regenerate into a scratch dir, compare sha256 to committed), `env-manifest`, `audit`, `verify-comite`, `test`. Empty-set targets must exit 0 with "nothing to verify yet" — precedent `nachocausal/Makefile:47,57`.
  - **A4 —** `requirements.txt` (pinned) + `env/pip-freeze.lock` + `.claude/` port of `auditor`/`comite` skills at a pinned nachocausal commit (or an explicit clause that governance tooling is invoked read-only from `~/nachocausal` at commit `bcd4633`).
  - **A5 —** `figures/` and `provenance/` directories created at freeze with `.gitkeep`. Verified with `git check-ignore --no-index`: `figures/*.png`, `docs/figures/*.png`, `dev/figures/*.png` are **NOT** ignored; `dev/<x>_raw/*.png` **IS** ignored (`.gitignore:3`) and `*.npz` **IS** ignored (`.gitignore:8`).
  - Exploration keeps the declared `dev/explore_*.py` naming (`dev/README.md:2`); no code is authored by this freeze.

- **Environment & seal:**
  - **No seal exists in this repo and none should be invented at freeze.** The only live seal is nachocausal's `sha256(nachocausal/thresholds.py) = 6e2c38881234cef48e859096b46f261cfa83ea8a2f6c955cc1dbc42537bfefd4` (`docs/preregistration_002.md:8`), which the inheritance ledger explicitly **disowns** (`herencia_nachocausal.md:67`: "es del contrato viejo"). `make verify-seal` therefore has **no object** in nachonumero; the freeze's analogue is `verify-freeze` over `docs/contrato_fundacional.md` + `docs/herencia_nachocausal.md` (DOSSIER-recorded sha256 `1d1203af…`, `9bf4a5d2…`).
  - **Pinned env (A6):** dedicated venv, `numpy==1.26.4` and `matplotlib==3.10.8` (both verified importable: numpy 1.26.4, matplotlib 3.10.8, python 3.12.3), Agg backend mandatory. A hard-fail `assert_environment()` on *both* numpy and matplotlib versions, modelled on `nachocausal/nachocausal/thresholds.py:21-32` (which pins numpy only — rule 6 makes the plotting version load-bearing, so it must be pinned too).
  - **Package-diff-clean check:** `pip freeze` vs committed `env/pip-freeze.lock` must diff **0 lines**, precedent `results/validation_provenance_launch.txt:4` (`package_docs_diff: 0 lines (must be 0)`). This is currently far from satisfied by the ambient interpreter: `pip freeze` = **383 packages** with `pytest==7.4.4`, `scipy==1.17.1`, `numba==0.60.0`, versus the 6-package sealed freeze recorded at `results/validation_provenance_launch.txt:10-15` (`pytest==8.4.2`). `numpy` resolves from `/usr/lib/python3/dist-packages`, `matplotlib` from `/home/ignac/.local/lib/python3.12/site-packages` — i.e. **system + user-site, no venv**, and `ls` finds no venv inside either repo.

- **Provenance capture:** one machine-emitted JSON sidecar per run at `provenance/<run_id>.json`, whose filename is referenced literally by its generator (so `audit.sh` check 5 — "committed data file with no generator reference" — passes; `.claude/skills/auditor/audit.sh` §5). Required fields: `git_commit` + `dirty` flag; `pip_freeze_diff_lines` (must be 0) and full freeze text; `uname` + `python_version` + `numpy_version` + `matplotlib_version` + `backend`; `channel: order+number`, `rho_status: KNOWN` (contract §1 `:24-26`); `milestone` + declared `terminal_token`; `rng_spec` (explicit `numpy.default_rng(seed)`) and `seed_band` with the negative constraint `∩ [2_000_000, 2_999_999] = ∅` (`CLAUDE.md:40-42`; `herencia_nachocausal.md:65-66`); `start_utc`/`end_utc`; and `figures: [{path, sha256, series_file, series_sha256}]`. Precedent for the *content* is `results/validation_provenance_launch.txt`, but that file is **hand-authored prose** (`grep package_docs_diff` finds it in no script), which is exactly the pattern to not inherit.

- **Run mechanics:**
  - This adjudication's committing step is a **single git commit** (docs only). Reversible pre-flight before it: `make audit && make verify-comite && make verify-figures` must all exit 0 on empty sets. Clean abort = do not commit; nothing else is touched, no seed is drawn, no seal is created.
  - Standing shape for every future M0–M3 artefact: **one foreground invocation, one process**, emitting numbers + series file + figure + provenance sidecar atomically; guards raise **before** any write, so a failed guard leaves the tree byte-identical. Reversible pre-flight = `dry-run` on declared DEV seeds with the verdict discarded (`nachocausal/Makefile:12`); the committing step is a separate, explicitly authorized invocation (`docs/preregistration_002.md`, "One-way"). Background runs only with a written relaunch note, per the fase-B precedent at `results/validation_provenance_launch.txt:17-18`.
  - Pre-M3, nothing above is authorized to run at all beyond deterministic proof aids (contract `:89`).

- **Reproducibility risks / ambiguities:**
  - **Rule 6 collides with the repo's own ignore rules.** `dev/README.md:2` and `.gitignore:1-3,8` declare generated outputs uncommitted, and the sole nachocausal figure precedent writes **all** PNGs to git-ignored `dev_ensemble_raw/p_tau_shape/` (`dev/explore_p_tau_shape.py:24,37-40`). Committing a figure under an ignored path triggers `audit.sh` check 4 (`ERROR: tracked file(s) are also gitignored`) and gates the audit. Fix: `figures/` (verified not ignored) + an explicit `!figures/` carve-out and a one-line reconciliation in `dev/README.md`.
  - **PNG hashes are version-coupled, not content-only.** Verified in-memory (no files written): two default `savefig` renders are byte-identical (`sha256 1b28100f…` twice), but the bytes embed a `Software: Matplotlib …` tEXt chunk (`b"Software" in raw` → True; no `Date`/`Creation Time` chunk in 3.10.8). Suppressing it via `metadata={"Software": None}` gives a different but equally stable hash (`912f2bae…`). So `figures/MANIFEST.json` sha256 is a valid token **only** under a pinned matplotlib; the spec should mandate `metadata={"Software": None}` and treat the committed **series file** as the primary auditable artefact, the PNG as its rendering.
  - **Rule 6 forces a plotting dependency into the number-producing script**, enlarging the numeric env that nachocausal deliberately kept minimal — `requirements.txt` mentions matplotlib **nowhere** and explicitly quarantines env-perturbing deps (CuPy/NumPy-2.x note, `requirements.txt` closing notes). Amendment: accept matplotlib in the single pinned env (do **not** split into a second "plotting" script, which would violate rule 6's "same script"), and compensate with the mandatory committed series file so a rendering drift can never silently change a reported number.
  - **The ambient environment is already unclean for figures.** Importing matplotlib emits `UserWarning: Unable to import Axes3D … multiple versions of Matplotlib being installed … the 3D projection is not available`. A script that silently drops a 3D panel would satisfy rule 6 with a mutilated figure. The venv + `assert_environment` + backend assertion must run *before* plotting.
  - **[UNVERIFIED]** which interpreter is the "sealed venv" of `results/validation_provenance_launch.txt:9`: `/home/ignac/.venv` and `/home/ignac/.venvs` both exist but the DOSSIER does not identify either, and I did not inspect them. The freeze should record the absolute interpreter path, not the phrase "sealed venv".
  - **Governance tooling gap** (already listed as A1/A4): with no `Makefile`, no `.claude/`, no `tests/`, `audit.sh` check 2 currently skips ("no application code detected") — the repo passes an audit *vacuously*. That is acceptable today but must not be the state in which the first M1 number is produced; the freeze should bind the toolchain port to "before the first committed script", not "eventually".
  - **Seed governance is correctly deferred but under-specified.** Contract §4.3 defers the virgin band to the future prereg — right call — but the freeze should already pin the *draw procedure* (single blind `default_rng(DRAW_SEED).choice(...)`, reproducible under the pinned numpy, per `docs/preregistration_002.md:20-23`) and a declared disjoint DEV pool (precedent `EXPLORE_POOL = 1_000_000..1_000_039`, ibid. `:17-19`), so the eventual band draw is auditable rather than negotiated.

### Mathematician brief

- **Computability:** Everything H1–H3 needs is decidable on the order relation alone, and cheaply. The observation is an isomorphism class of a finite **partial** order (locally finite poset, `biblioteca/derived-md/Libro_basico.md:69` = Surya LRR §1/§3); every quantity in play is an *order invariant* in Surya's sense (label-independent function on the poset, `Libro_basico.md:80`). Cardinality `N = |C|` is O(1), comparable-pair count `S_n` is O(n²), longest chain / height is O(n+m) by DAG DP. **What is not computable is the object H2 quantifies over:** exact TV between unlabeled-poset laws requires enumerating iso classes, and the count of posets on n elements is 2^{n²/4+o(n²)} (Kleitman–Rothschild, cited `Libro_basico.md:87`), with no known polynomial poset-isomorphism algorithm. Consequence for the freeze: M2 must be settled **analytically at copula level** (the route Thm 3.8 already uses, `docs/manuscript_limits_draft.md:566-604`), never by computing TV; and any post-M3 estimator must be a *pre-frozen finite statistic vector*, not the iso class. Rule 6 (mandatory figure) is mathematically well-aligned here: it forces the statistic to be low-dimensional and plottable.
  On the τ(n) gate: nachocausal's abstain gate is calibrated *conditionally* on n = number of minimal elements against a data-independent uniform null at GATE_ALPHA = 0.01 (`nachocausal/thresholds.py:131-141`). Conditional validity implies marginal validity under a random N, so the gate **transfers**; but conditioning on a cardinality-like order statistic discards exactly the volume signal the new channel is built to exploit. Any order+number estimator that conditions on `n` is provably blind to H1.

- **Order observable:** The step relies on the pair `(iso class of C, N)` — and the first structural amendment the freeze must make is that **this is not a new σ-algebra**: `N = |C|` is an order invariant, so `P^{order+number}_{g,ρ}` is *definitionally the same object* as `P_{g,ρ}` (row 1 of the table, `manuscript_limits_draft.md` §2.3, ~line 269). "Known ρ" is an inference-side statement (the model is indexed by g at fixed known ρ), not an extra observation. What actually changes versus `fixed_n` is **conditioning**, not observability. Stating this in M0 is what makes the no-mixing lemma non-vacuous.
  The no-mixing lemma the contract proposes for M0 (`contrato:56-58`) is **already `[PROVED]` in the archive**: Lemma 2.1 (`manuscript_limits_draft.md` §2.3) gives that conditioned on N=n the n points are i.i.d. `vol_g/vol_g(P)`, hence the conditional law of the unlabeled order given N=n is *exactly* `P_{g,n}`. M0 should cite it, not re-derive it. Its immediate closed form is the whole content of the channel:
  `P^{order+number}_{g,ρ}(A, n) = e^{-λ}λ^n/n! · P_{g,n}(A)`, `λ = ρ·Vol_g(P)`,
  so the joint law is in bijection with the pair `(λ, {P_{g,n}}_{n≥0})`, and — since Poisson has full support on ℕ — **TV = 0 in the new channel ⇔ `Vol_g(P)=Vol_{g'}(P')` AND `P_{g,n}=P_{g',n}` for every n ≥ 0.** There is **no interaction term**. This is the decisive amendment to H2 (`contrato:42-46`): "does order×number separate laws that neither factor separates alone" is answered **NO, provably**, by the factorization. The genuine new content is only (i) the scalar `Vol`, and (ii) the upgrade of the quantifier from *some n* to *all n* — i.e. exactly OP-1.2's distinction between items (1) and (2) (`docs/plan_operativo_15_julio_2026.md:230-232`). H2 must be restated in that vocabulary to be well-posed.

- **Relevant invariants:** Number↔volume (`E[N] = ρ·Vol_g(P)`) is the load-bearing one: "Number ∼ Spacetime Volume" and `n ∼ ρ_c V` with the Poisson law (Surya LRR §3, `Libro_basico.md:232,253,264`); Sorkin's slogan in the form "Number = Volume, hence Order + Number = Geometry" (`derived-md/Sorkin_2008_Light_Links_and_Causal_Sets_Dice08.md:68`); Myrheim 1978 / HKMM as the reason order alone leaves the conformal factor free (`Libro_basico.md:150,176`). For the order factor: the **ordering fraction** `R = 2S_n/(n(n-1))` = probability a pair is related, i.e. Myrheim–Meyer (Meyer 1988, `Libro_basico.md:438-446`) — this is precisely the invariant carrying Theorem 3.9's separation (`manuscript_limits_draft.md:605-660`), so it is the correct candidate for the "order" half of the joint witness. Longest chain as discrete timelike geodesic distance (Myrheim 1978; Brightwell–Gregory 1991, `Libro_basico.md:516`) and future-volume (the sealed prereg-002 observable, `manuscript_limits_draft.md` §4) are the other inheritable invariants.

- **Analytic / continuum target:** The benchmark the step should approach is the Number = Volume correspondence with Poisson fluctuation `δN/N = 1/√(ρV)` (`Libro_basico.md:315`), which fixes the achievable rate: from N alone, `λ = ρ·Vol` is estimated at relative precision `1/√n`, so any parameter entering through `Vol` inherits relative precision `~1/(2√n)`. This matches the archive's own forecast ("distinguishable through cardinality alone at precision ~1/√n", `manuscript_limits_draft.md` "What Theorem 3.1 does not say" item 2, ~lines 438-443). For H3 the continuum target is the theorem-level statement that an event horizon needs the *full* past of 𝒥⁺ — Eichhorn–Gamito–Stokes state flatly that "to define an event horizon in a causal set, an infinite sprinkling is required" (`derived-md/Towards black-hole horizons and geodesic focusing in causal sets.md:173`, §III); their legitimate finite-patch surrogate is the **apparent** horizon via sign change of a discrete expansion on ladders (ibid. abstract, line 16, and §IV) — the only continuum target of horizon type this program may aim at post-M3.

- **Caveats:**
  - **H1's witness certificate is mathematically invalid as written.** `contrato:38-39` applies `TV_lower_f = max(0, |μ_P − μ_Q| − radius_P − radius_Q)` with `f = N`, but the inherited protocol requires `f: Ω_n → [0,1]` (`plan_operativo_15_julio_2026.md:257`). `N` is unbounded, so `|E_P N − E_Q N|` is not a TV lower bound: for `Poi(1000)` vs `Poi(1010)` the formula returns ≥ 10 while TV ≤ 1. **Amendment:** replace it with the exact Poisson Hellinger affinity `∫√(pq) = exp(−(√λ−√λ′)²/2)`, which with the manuscript's own convention (`H² = ∫(√p−√q)² ∈ [0,2]`, Prop 3.6, `manuscript_limits_draft.md:551-558`) yields the rigorous closed form `TV ≥ 1 − exp(−(√λ−√λ′)²/2)`. The correct separation scale is `|Δλ|/√λ`, not `|Δλ|`.
  - **The family choice, not the channel, decides H1 — and the contract does not pin it.** In 1+1 Schwarzschild EF coordinates `det g = −1`, volume element `dv dr` (`manuscript_limits_draft.md` §2.1, ~lines 216-226). Therefore: (a) on a **fixed EF rectangle** the volume measure is Lebesgue for every mass (Prop 3.4, `manuscript_limits_draft.md:518-524`), so `Vol` is τ-independent, `N` is *exactly uninformative*, and the new channel collapses onto `fixed_n`; (b) on the **dilation orbit** the volume differs only because the *patch* co-scales by s² (Thm 3.1 proof, `:404-412`; §2.1 `:245-249`) — so `N` identifies the *patch volume*, and M only via the convention that ties patch to M. H1's phrase "los volúmenes de parche difieren cuando M difiere" (`contrato:35-37`) is true only under (b) and false under (a). This is not a detail: nachocausal's own sealed geometry is case (a) (`nachocausal/thresholds.py:37-41`, `BOX_AREA = T_EDGE*R_EDGE = 7.2`, independent of `R_S = 0.5`), so **no part of the successor program may reuse that patch design for H1.**
  - **There is a strictly better H1 already proved in the archive.** On a **fixed Kruskal box**, Prop 3.3 (`manuscript_limits_draft.md:508-516`) gives `P_{g,n}` identical for every mass and every n (`I ≡ 0`) while total volume carries the global factor `16M²`. By the factorization above the joint TV then equals the N-marginal TV *exactly*: `TV = TV(Poi(16ρAM²), Poi(16ρAM′²)) ≥ 1 − exp(−8ρA(M−M′)²)`. This is an identity, not a bound, with all order content provably zero — a cleaner, fully closed-form M1 than the dilation-orbit version. Recommend the freeze adopt it as H1's canonical family.
  - **H3 is already proved verbatim by the inherited theorem; do not re-prove it.** Theorem 3.2 quantifies over "any σ-algebra of observables determined by the restriction of the geometry and of a sprinkling to P alone" (`manuscript_limits_draft.md:457-470`) and its construction uses completions agreeing on a neighbourhood of a causally convex P — hence identical `Vol_g(P)` *and* identical `P_{g,n}` for all n, hence identical joint law for every ρ. H3 is a one-line corollary; `contrato:47-50` should be downgraded from "enunciar y probar" to "record as corollary", or M1/M3 effort will be spent on a null result.
  - **Terminal `M1_SEPARATION_DEGENERATE` is reachable and the contract should say when.** Under family (a) above it is *forced* (`Δλ = 0`). Freezing the family before M1 is therefore not bureaucracy — it is what prevents the M1 terminal from being selected post hoc by the family choice.
  - **What the freeze must pin down for H2 to be decidable:** (1) whether the patch is specified in a chart tied to the parameter (co-scaling / Kruskal) or fixed in EF — the three options give three different, already-proved answers; (2) whether `Vol_g(P)` is a known function of M or a free nuisance parameter (if free, `N` identifies only the nuisance and the program reduces to `fixed_n` modulo it); (3) the parameter space dimension (M alone vs (M, patch scale), which the dilation orbit entangles by construction); (4) causal convexity of P, required both for Lemma 2.1's order law to be intrinsic and for the H3 corollary; (5) that ρ is not merely *known* but *identical* across every compared pair; (6) the n-quantifier — all n ≥ 0, some n, or asymptotic contiguity (OP-1.2 items 1/2/3, `plan_operativo_15_julio_2026.md:230-232`); (7) whether the observable is the iso class or a frozen finite statistic vector.
  - Note that Theorem 3.9 (`manuscript_limits_draft.md:605-660`) already separates **absolute** τ = r_s order-only at fixed n on the fixed-corner diamond family — because fixing the corners pins the patch in absolute coordinate units, escaping Thm 3.1's orbit. So "absolute mass is what order-only provably could not get" (`contrato:10-13`) is family-relative and, stated without the family, equivocates between two proved results pointing opposite ways. The freeze must carry the family in the sentence.
  - `[UNVERIFIED]` I did not locate the FWP annex files (`first_witness_pair_candidates.md`, `op12_tv_zero_3p1.md`, `wp4_fisher_localization_floor.md`) in this session; my reading of Lemma 2.1, Props 3.3/3.4 and Thms 3.1/3.2/3.8/3.9 rests on the manuscript's stated content and proof sketches, not on the annex proofs.
  - `[UNVERIFIED in biblioteca]` the Poisson Bhattacharyya identity `exp(−(√λ−√μ)²/2)` is standard but I found no `biblioteca/` document stating it; it is an elementary one-line computation and should be proved inline in M1 rather than cited.

### Mathematical logic brief

- **Formal status:**
  - *Definitions (inherited, sound):* the two channels — `fixed_n` = law conditioned on `N=n`; `order+number` = law where `N` is observable (`/home/ignac/nachocausal/docs/claim_grammar.md:196-199`); the symbol `P^{order+number}_{g,ρ}` (`manuscript_limits_draft.md:271`); Lemma 2.1, cardinality conditioning, `[PROVED]` (`manuscript_limits_draft.md:277-281`).
  - *Inherited theorems (cited, not re-claimed):* Thm 3.1 `[PROVED]` (`manuscript_limits_draft.md:365-392`), Thm 3.2 `[PROVED] as a definitional theorem` (`:457-484`).
  - *Contract §2 H1* is presented as "candidato a primer teorema" (`contrato_fundacional_borrador.md:34-41`) but its quantified content already exists in nachocausal as **Remark A3** with an explicit Bhattacharyya affinity `exp(−(√λ−√λ′)²/2)` and `1/√n` precision (`research_program/models/first_witness_pair_candidates.md:107-112`), echoed in `manuscript_limits_draft.md:438-441` with the hedge "*typically* distinguishable". Correct status: **conditional/near-corollary re-statement of inherited Remark A3**, not a new theorem. Remark A3 is *absent* from the inheritance ledger (`herencia_nachocausal.md:35-46` cites only OP-1.2 §5 and OP-1.3) — a priority gap against contract rule 5 (`:103-104`).
  - *H2* (`:42-46`) is an **open question**, correctly labelled as such, but mis-formalized (see Equivalence claims).
  - *H3* (`:47-50`) mixes registers: "*es* independiente del canal" (assertion) followed by "*enunciar y probar*" (task). Status must be **conjecture with expected easy proof**, and the inherited status label `PROVED as a definitional theorem` — an existential whose witness pair is described, not exhibited (`manuscript_limits_draft.md:470-484`) — must not be silently upgraded when transported.
  - No Lean artefact in `~/nachonumero` (dossier: no code). nachocausal's `formal/HorizonFormal/` formalizes ideals/chain-ends/horizon-as-ideal (e.g. `formal/HorizonFormal/HorizonFormal/Accessibility.lean:33` `accessesIdeal_iff_mem`), i.e. **nothing about sprinkling laws, TV or Poisson**; no inherited machinery supports H1–H3 formally. [Verified by file listing/grep this session.]

- **Quantifier / dependency order:**
  - **Load-bearing omission:** the contract declares `RHO_STATUS = KNOWN` (`:24-26`) but never declares that ρ is a **fixed constant common to both members of every compared pair and not an element of the parameter space**. Without that stipulation H1 is *false*: extend the Thm 3.1 dilation orbit by ρ ↦ s^{−2}ρ; then ρ·Vol is invariant, the N-marginals coincide, and (with Thm 3.1's fixed-n equality) the joint law coincides — TV = 0 in the new channel too. This matches `claim_grammar.md:200-203`: "N informa sobre el producto `rho V`; por sí solo no separa `rho` y `V`". So H1's truth rests on a *stipulation about the parameter space*, not on a geometric fact.
  - **Consequence for the central question (`:10-13`):** what the channel identifies is `ρ·Vol_g(P)`, i.e. mass **in units of ℓ = ρ^{−1/d}** (`claim_grammar.md:205-215`), not "masa absoluta" in physical units. The word "absoluta" must be qualified ("absolute given ρ / in units of ℓ"), or the contract sits one inch from a prohibited form (`claim_grammar.md:222-225`).
  - **Pair-transport quantifier:** H1 says "los volúmenes de parche difieren cuando M difiere" (`:36-37`) without writing the patch transport. Thm 3.1's orbit compares `(g_{r_s}, P)` with `(g_{s r_s}, Φ_s(P))` — mass *and* patch co-scale (`manuscript_limits_draft.md:243-247`). For a *fixed* patch and two masses there is no Thm 3.1 obstruction to lift, so the pairing must be written explicitly or H1 quantifies over the wrong set.
  - **Order that must be frozen before anything:** parameter space Θ (family of geometries) → patch specification → ρ → orbit/pairing → witness → any numeric evaluation. OP-1.3 requires "selección del testigo separada de certificación" (`plan_operativo_15_julio_2026.md:271-272`); the contract does pre-specify `f = N`, which is good pre-registration hygiene even though the witness is malformed.
  - **Post-hoc degrees of freedom, concretely:** (i) §6 says freezing fixes "familia de geometrías, enunciados exactos de H1–H3, terminales" (`:126-128`), yet the text contains **none of the three**: the family is deferred to M0 with its own terminal `M0_FAMILY_NOT_SPECIFIABLE` (`:56-61`), and H1–H3 are prose. Freezing "tal cual" freezes a charter that defers its own declared object — the freeze is vacuous on its main content, and the family can later be chosen to make H1/H2 come out. (ii) M3 says "Solo con M1 y M2 resueltos" (`:88`) while `M2_CHARACTERIZATION_OPEN` and `M1_OPEN_BLOCKED` are legal terminals; "resuelto" is undefined, so the gate is discretionary. nachocausal's OP-1.2 carries the precedence rule that only the first two terminals permit advance (`plan_operativo_15_julio_2026.md:244-251`); the contract's M2 list drops it.
  - **Patch and ground truth:** the patch is specified in the embedding (`Φ_s(P)`), which is admissible only because the patch indexes the *law/hypothesis pair*, never the data. The contract never states this, so rule 4.1 ("el embedding oculto solo puntúa; nunca define ni guía observables", `:97`) reads as violated on its face. Same for H2's constraint `Vol_g(P)=Vol_{g′}(P′)`: a condition on hidden objects restricting the hypothesis set, not an observable — admissible, but must be said.

- **Equivalence claims:**
  - **The one exact equivalence the contract needs is missing, and its absence is what makes H2 ill-posed.** Since `N` is the cardinality of the observed unlabeled poset, it is *measurable with respect to the order* — `P^{order+number}_{g,ρ}` is just the unconditioned law `P_{g,ρ}` ("Law of the unlabeled poset including random cardinality", `manuscript_limits_draft.md:269`), and by Lemma 2.1 (`:277-281`) it decomposes as the Poisson mixture of the fixed-n laws. Hence, for pairs with equal mean (`ρVol_g(P)=ρVol_{g′}(P′)`): `TV(P_{g,ρ},P_{g′,ρ}) = Σ_n Poi(μ;n)·TV(P_{g,n},P_{g′,n})`, so **joint TV = 0 ⟺ fixed-n TV = 0 for every n in the support**. There is no interaction term: the joint channel adds exactly the mean `ρ·Vol` and nothing else. H2's phrasing "la interacción orden×número separa leyes que ningún factor separa por sí solo" (`:44-45`) is therefore **formally void as stated**. The genuine open question survives, restated: characterise the volume-matched pairs on which fixed-n blindness holds *for all n* (Thm 3.1 supplies blindness only on pairs whose volumes *differ*). This restatement is also what makes M2's terminals decidable.
  - **M0's "no-mixing lemma" is stated backwards:** "proyección a orden recupera el canal fixed-n condicionado" (`:57-58`). Projection/marginalization over N yields the *mixture*, not `P_{g,n}`; the fixed-n channel is recovered by **conditioning** on `N=n` (Lemma 2.1, `manuscript_limits_draft.md:277-281`). One-way vs iff also matters here: fixed-n TV = 0 does **not** transfer to the joint channel (that is the whole point), while joint TV = 0 *does* imply fixed-n TV = 0 a.e.-n. The lemma should be stated as that one-way implication plus the mixture identity above.
  - H3 is an existential non-measurability claim; its order+number version needs the witness completions to agree on a neighbourhood of P (hence equal `Vol`), which the inherited construction already delivers (`manuscript_limits_draft.md:474-482`). Provable, but by re-deriving the construction — not by asserting channel-independence of the *conclusion*.

- **Type / object discipline:**
  - **Hard type error in H1's certificate.** OP-1.3 defines the witness as `f: Omega_n -> [0,1]` (`/home/ignac/nachocausal/docs/plan_operativo_15_julio_2026.md:257`). The contract instantiates `f = N` (`:38`). Three faults at once: (a) **domain** — `Ω_n` is the fixed-n sample space, on which `N ≡ n` is constant, so `f = N` is the zero-information witness there, and importing a `fixed_n` device into `order+number` is exactly the channel-mixing the contract's own §1 forbids (`:29-30`); (b) **range** — `TV ≥ |E_P f − E_Q f|` requires `f` valued in `[0,1]`; with unbounded `N` the right side is unbounded while `TV ≤ 1`, so the claimed lower bound is false/vacuous (e.g. mean gap 5 gives "TV ≥ 5"); (c) **estimates vs population means** — OP-1.3 writes `mu_hat` with concentration radii, multiplicity correction and generator error (`:266-274`), i.e. a **Monte-Carlo** certificate; the contract drops the hats (`:39`, cf. the ledger which preserves them, `herencia_nachocausal.md:46`) while M1 declares "análisis determinista; sin datos de validación" and no simulations before M3 (`:67, :89`). As written, H1's stated route requires simulation that the same document forbids. Fix available and inherited: the analytic bound `TV ≥ 1 − exp(−(√λ−√λ′)²/2)` from Remark A3 (`first_witness_pair_candidates.md:107-112`), or the exact two-Poisson TV — no sampling, no radii, deterministic.
  - **Symbol collisions in the founding text.** `P` denotes the patch (`:18, :44, :56`) and simultaneously a probability law (`μ_P`, `radius_P`, `TV(P,Q)`, `:38-39`). `M` denotes the mass (`:11`) while the same document's inherited convention uses `(M,g)` for the manifold (`:18`, cf. `manuscript_limits_draft.md:457-459`). In a text whose function is to host exact theorem statements this is not cosmetic. Recommend: patch `D`/`U`, manifold `𝓜`, mass parameter `r_s` or `M` (one of them, declared), laws `𝒫,𝒬`.
  - **Category of "clases residuales" (H2/M2, `:42, :80`)**: these are equivalence classes of the relation "same joint law" on the **parameter space Θ = {(g, patch)}**, not classes of causal sets. `M2_RESIDUAL_CLASS_CHARACTERIZED` does not say which relation on which space, nor which of OP-1.2's three inequivalent senses is meant — equality at one `n`, for all `n`, or asymptotic contiguity (`plan_operativo_15_julio_2026.md:229-233`). By the mixture identity, "for all `n`" is the operative one; the contract must adopt that trichotomy or the terminal is undecidable.
  - **Rule 6 (PI-imposed, refinement only):** for theorem-type terminals (M0–M2) the object "gráfica de un resultado" is undefined; the fix is to type the figure — for a theorem, the committed script emits a *verification* figure (e.g. certified bound vs exact TV on a declared grid) and the text must state the figure is **illustrative, never evidentiary**. Also, "un resultado sin figura no es reportable" (`:109`) must not become a channel for suppressing negative/INCONCLUSIVE terminals; state explicitly that failure and NO-GO terminals are reported with the same standing.

- **Caveats:**
  - The `f = N` / OP-1.3 defect (domain `Ω_n`, range `[0,1]`, `μ̂` vs `μ`) is anchored at `plan_operativo_15_julio_2026.md:257,266,270-274` vs `contrato_fundacional_borrador.md:38-39`. This alone warrants **freeze with amendments**, not freeze as is.
  - The H2 no-interaction identity follows from Lemma 2.1 (`manuscript_limits_draft.md:277-281`) plus the definition at `:269`; I did not execute any computation and it is not written anywhere in either repo — the derivation is elementary but its **absence from both repos is verified**, so treat the identity as a proposed M0 lemma, `[UNVERIFIED]` as an existing repo artefact.
  - The ρ-co-scaling counterexample to an unqualified H1 (ρ ↦ s^{−2}ρ ⇒ TV = 0 in the joint channel) is derived from Thm 3.1 (`manuscript_limits_draft.md:365-392`) + `claim_grammar.md:200-203`; it is **not stated in either repo** and is `[UNVERIFIED]` as an existing artefact. It should be frozen *into* the contract as the companion remark that fixes H1's quantifiers.
  - Remark A3's inheritance gap (`first_witness_pair_candidates.md:107-112` missing from `herencia_nachocausal.md:35-46`) is verified by reading both files; whether M1 would in fact over-claim depends on future text and is prospective.
  - Numerical strength of the Bhattacharyya bound at any specific `λ, λ′` is `[UNVERIFIED]` — no computation run, per the read-only mandate.
  - §6's self-referential gap (freeze fixes items the text defers, `:126-128` vs `:56-61`) is verified from the text; it is a *structural* defect regardless of intent, and is cheaply repaired by declaring the contract a **procedural charter** whose family / exact H1–H3 statements / terminal precedence are frozen at a separate M0 freeze under the same comité discipline.
  - I found no evidence of any guardrail violation in the current documents: no numbers, no seeds, no thresholds, no simulations authorized pre-M3 (`:89`); nothing here touches `RESPECT_SEAL_FREEZE` or `NO_GROUND_TRUTH_LEAKAGE` beyond the *unstated* patch-indexing convention flagged above.

### Physicist brief

- **Coordinates & patch:** The step must inherit the project chart: ingoing Eddington–Finkelstein \((v,r)\), \(g_\tau=-(1-\tau/r)dv^2+2\,dv\,dr\), horizon at \(r=\tau\), volume element \(dv\,dr\) with \(\det g=-1\) (`manuscript_limits_draft.md:214-228`); the literature anchor sprinkles the same 1+1D Schwarzschild slice in an EF-type \((t_*,r)\) chart and notes the induced metric has "constant determinant, implying a constant sprinkling density… also if we use \((t_*,r)\)" (`biblioteca/derived-md/Towards black-hole horizons and geodesic focusing in causal sets.md:135`, with \(t_*=t+2M\ln|(r-2M)/2M|\) at line 140 — note \(t_*\neq v\), so the contract must name *which* EF-type chart, since "the same coordinate box" is chart-dependent). **The patch-definition problem has a sharp answer in this channel:** because \(\det g=-1\), \(\mathrm{Vol}_g(P)\) is exactly the EF *coordinate area* of \(P\); a patch pinned by fixed EF coordinates therefore has **mass-independent volume** for every \(\tau\) (Prop. 3.4: "the volume measure is Lebesgue for every mass", `manuscript_limits_draft.md:517-519`), and the same happens on a fixed Kruskal box (Prop. 3.3, `:507-515`). Hence H1 is *false* for coordinate-fixed patches and holds only for patches transported covariantly with the dilation, \(P\mapsto\Phi_s(P)\), \(\mathrm{Vol}\propto s^2\) (`:245-248`, `:365-402`). Finiteness forfeits, permanently, any asymptotic statement: the event horizon is not \(\mathcal D(P)\)-measurable (Thm 3.2, `:457-481`), and adding the scalar \(N\) cannot make a finite causally convex patch see \(\mathscr I^+\) — H3 is physically correct as a permanent limit.
- **Physical meaning of the signal:** In the joint channel the *number* contributes exactly one continuum scalar — the patch volume in Planck units ("Number = Volume", hence "Order + Number = Geometry", Sorkin Dice08, `derived-md/Sorkin_2008_Light_Links_and_Causal_Sets_Dice08.md:68`; Bombelli 1987 thesis: element count = volume in Planck units at ≈Planck density, `derived-md/Bombelli_1987_PhD.md:1472`). So \(N\) tracks \(r=2M\) only *indirectly*: on the dilation orbit a dimensionless-ratio patch has \(\mathrm{Vol}=A\,\tau^2\), so \(N\sim\mathrm{Poisson}(\rho A\tau^2)\) and \(\tau\) is read off at relative precision \(\sim 1/(2\sqrt n)\) — already recorded in nachocausal as Remark A3: "typically distinguishable through cardinality alone at precision \(\sim1/\sqrt n\)" (`manuscript_limits_draft.md:438-442`). The genuinely horizon-sensitive content stays in the *order* factor: singularity-truncated futures of interior elements versus exterior ones (in-patch future-volume score, sealed PASS, `:877-887`), which the closed program was explicit is a **singularity-truncation cut, not a trapping surface** (`:126-129`, and C3-early `REJECTED_HAYWARD`: "funnel tracks singularity truncation, not trapping", `:951`). Any bimodality of a future-volume/funnel statistic in the new channel therefore inherits the Hayward regular-BH control as a mandatory falsifier, not an option.
- **Sprinkling domain:** Poisson process of intensity \(\rho\) w.r.t. \(\mathrm{vol}_g\) on a finite-volume patch, with \(N\sim\mathrm{Poisson}(\rho\,\mathrm{Vol}_g(P))\) and Lemma 2.1 conditioning (`:263-277`). "\(\rho\) known" is physically defensible — \(\rho=\ell^{-d}\) is a constant of nature in causal set theory, not a fitted nuisance (Bombelli 1987 above) — but it is not free: it smuggles in exactly **one** continuum datum, an absolute length unit. The contract should say this in §1 so H1 can never be read as more than "N supplies volume in units of \(\ell^{d}\)". Forfeited guarantees: no declared \(\rho\)/N levels, no declared geometry family, no chart, no patch-specification rule anywhere in the contract (all deferred to M0 — correct sequencing, but the manuscript's own card requires "dimension and family; chart and patch; channel; target and loss", `:311-315`).
- **Claim boundary:** A freeze verdict here claims only that a *theory* contract is well-posed. It does **not** claim: metric reconstruction (`NO_RECONSTRUCTION_CLAIM`); recovery of the global event horizon (Thm 3.2, permanent); any 3+1D or Kerr statement; any empirical result whatsoever (no simulations authorized pre-M3, contract lines 84-93). Even if M1 succeeds, the claim is *absolute scale from cardinality* — the causal-set slogan formalized — not horizon localisation. The regular-black-hole caveat from the anchor paper stands: an interior/exterior partition based on timelike-curve length "likely does not allow a partition" for Hayward-type regular black holes (`Towards black-hole horizons…:195`), and the paper's own ladder in/out classification "us[es] embedding information, rather than a causal-set-intrinsic way" (`:482`) — a live `NO_GROUND_TRUTH_LEAKAGE` tripwire for anyone importing the state of the art into this repo.
- **Caveats:**
  - **AMENDMENT 1 (blocking, H1).** State H1 conditional on a *geometric* patch specification (dimensionless ratios \(v/\tau, r/\tau\), or invariantly-specified diamond corners). Cite Prop. 3.3/3.4 (`manuscript_limits_draft.md:507-523`) and Eichhorn `:135` as the reason: with \(\det g=-1\), coordinate-fixed patches give mass-independent \(\mathrm{Vol}\), Poisson means coincide, and H1's premise "los volúmenes de parche difieren cuando M difiere" (contract line 36) fails.
  - **AMENDMENT 2 (blocking, H2).** As written, H2 is structurally near-empty in the *exact* case: the joint law is (Poisson\((\rho V)\) weights) ⊗ (fixed-\(n\) order laws) by Lemma 2.1 (`:273-277`), so exactly matched \(V\) ⇒ identical weights ⇒ the joint laws are equal iff the fixed-\(n\) laws are equal for every \(n\). No "order×número" interplay can separate what neither factor separates alone under exact volume matching. Restate H2 as (i) a *rate/efficiency* question (does \(N\) add information about a relative parameter when volumes are only near-matched?) and (ii) name a canonical volume-matched family — the fixed EF rectangle of Prop. 3.4 is the natural one, with the explicit warning that QMD fails there, finite Fisher is undefined, and only an order-\(1/n\) two-point floor is known with attainment open (`:517-523`).
  - **AMENDMENT 3 (dimension gating).** The gate at M3 is sound, but add the channel-specific physics: 1+1D is *more* degenerate for order+number than for order-only, because the coordinate volume density is exactly uniform (\(\det g=-1\)), so \(N\) is blind to the radial location of a fixed-area patch; in 3+1 Schwarzschild coordinates the \(r^2\sin\theta\) weight breaks that degeneracy [derivation from the standard metric; **not** stated in the repo — mark `[UNVERIFIED]` until written up]. Consequence: 1+1D must not be the default; it is admissible as a proof template (Thm 3.8 style) only. This is consistent with, and independent of, comité 049 §4's plausibility judgement on \(Q_{\rm trap}\); the codimension-2 obstruction is separately anchored at `manuscript_limits_draft.md:130-135` ("in 1+1 dimensions there is no spatial 2-sphere carrying a standard null expansion") — note the anchor paper's 1+1D "discrete expansion" is a pencil-area *proxy* whose continuum referent is the spherically-symmetric 3+1 \(\Theta_{\rm out}\) (`Towards black-hole horizons…:214-225`, `:577`), not an intrinsic 1+1D object.
  - **AMENDMENT 4 (priority, non-blocking).** H1/M1 must cite Remark A3 (`manuscript_limits_draft.md:438-442`) as prior *in-project* statement, not only OP-1.2 §5; the contract currently cites only the latter (contract lines 36-41, `herencia_nachocausal.md:35-37`). Rule 5 already forbids novelty language; make the audit target explicit so `M1_POISSON_SEPARATION_PROVED` cannot be dressed as a discovery.
  - **Rule 6 implementation refinement (PI rule kept intact).** For this channel the mandatory M1 figure should be the two Poisson pmfs with the \(\mathrm{TV\_lower}_f\) band drawn on them — that is precisely the plot in which a trivial separation is visible as trivial. Add one line: the hidden embedding may appear in a figure only as an overlay emitted by the scoring step, never as an input to the plotted observable (contract rule 4.1).
  - Contract §5 correctly refuses to reopen the abandoned north (`manuscript_limits_draft.md:141-152`) and correctly leaves \(Q_{\rm trap}\) out; no physics objection there.

## 5. Falsifier attack

- Concrete failure modes:
  1. **"Freeze as-is" freezes a vacuum.** §6 of the contract promises that the act of freezing fixes "familia de geometrías, enunciados exactos de H1–H3, terminales" (`nachonumero/docs/contrato_fundacional_borrador.md:126-128`), yet none of these exist in the document: H1 cites an invalid certificate, H2 is informal, the family is unnamed, and M0 is where the family gets defined (`:56-58`). Freezing tal cual creates a freeze-shaped object with no binding content — freeze theater. The logician's "procedural charter + separate M0 freeze" diagnosis is confirmed against the text.
  2. **H1's certificate is a verified triple contradiction, not a matter of taste.** Contract `:38-39` invokes "el testigo `f = N` y el certificado OP-1.3", but OP-1.3 requires `f: Omega_n -> [0,1]` (`nachocausal/docs/plan_operativo_15_julio_2026.md:257`) — on `Omega_n`, N is the constant n and is unbounded across n; and OP-1.3's formula uses Monte-Carlo `mu_hat` (`plan_operativo:266`) while M1 forbids simulation ("Análisis determinista; sin datos de validación", contrato `:66-67`). The mathematician and logician are right; freeze-as-is would seal a wrong statement.
  3. **H1's truth value is a function of the unfrozen family — the contract's single worst hole.** Verified: fixed EF rectangle has Lebesgue volume measure for every mass (`manuscript_limits_draft.md:517-524`, Prop 3.4) so N is exactly uninformative there; fixed Kruskal box has normalized law mass-independent but total volume carrying `16M²` (`:508-516`, Prop 3.3) so N carries everything. M1's terminal (`M1_POISSON_SEPARATION_PROVED` vs `M1_SEPARATION_DEGENERATE`, contrato `:70`) is therefore *chosen*, not *discovered*, by whoever picks the family after the freeze. The mathematician sees this — but his own fix has a defect, see "Freeze violations".
  4. **The physicist's Amendment 1 contains a verified error.** His brief claims "det g=−1 ⇒ coordinate-fixed patches have mass-independent volume (Props 3.3/3.4)". Prop 3.3 states the opposite for Kruskal boxes: the conformal factor contributes a global `16M²` to *total* volume; only the *normalized* measure is mass-independent (`manuscript_limits_draft.md:508-516`). Blanket-citing 3.3 for mass-independent volume conflates the two propositions. If Amendment 1 is adopted verbatim it would encode a false dichotomy (all coordinate-fixed patches sterile) that contradicts the mathematician's canonical family, which *is* a coordinate-fixed Kruskal box. The two blocking amendments are mutually inconsistent as written; the committee cannot adopt both without reconciliation.
  5. **The engineer's `.gitignore` fix is a no-op with a failure mode.** Verified: `nachonumero/.gitignore` contains no `figures/` entry — figures are already committable. His proposed "figures/ + !figures/ carve-out" adds an ignore only to negate it; gitignore negation silently fails when a parent directory is excluded, so this "fix" can *introduce* the very risk it claims to remove. Also his "committing step = single docs-only git commit" contradicts his own A1 (porting Makefile + `.claude` skills — not docs).
  6. **Herencia priority gap confirmed.** `nachonumero/docs/herencia_nachocausal.md` §3 (`:33-46`) cites OP-1.2 §5 and OP-1.3 but omits Remark A3 (`nachocausal/research_program/models/first_witness_pair_candidates.md:107-112`), which already states the Bhattacharyya affinity `exp(−(√λ−√λ')²/2)` and the `1/√n` precision — i.e., H1's quantitative core exists in the predecessor's record. Under contract rule 5 (`contrato:103-104`) M1 cannot be reported with discovery language; the ledger as frozen would permit exactly that.

- Ground-truth leakage: nachonumero has no hidden embedding yet, so leakage is prospective — but rule 6 builds the channel in advance. The physicist's refinement legitimizes the hidden embedding appearing "in figures as scoring-step overlay". Rule 6 makes figures *mandatory for every exploration result* (`contrato:105-112`); if dev-phase figures may carry ground-truth overlays, the researcher's eye iterates observables against the visible truth — visual tuning is tuning. NO_GROUND_TRUTH_LEAKAGE requires the refinement to state: ground-truth overlays appear only in post-freeze scoring figures, never in dev-iteration figures (consistent with founding rule 1, `nachonumero/CLAUDE.md:22-23`). The physicist's own note that the anchor paper's ladder classification uses embedding info is [UNVERIFIED] in this session — it must not enter frozen text as fact.

- Freeze violations:
  1. **Freeze-with-amendments in-session risks repeating the 048/049 pattern.** The contract demands adjudication "en sesión independiente" (`contrato:4-5`); if wave-1 experts rewrite H1–H3 and the family *in this session* and the chair freezes the rewritten text without a second look, the frozen object was never reviewed blind by anyone. The closure record itself documents this failure shape: 048's "mitad reconvene nunca convocada" is flagged as `MOOTS_NOT_ANSWERS` (`nachocausal/docs/program_closure_note_2026-07-30.md:95-97`), and 049's revise-without-reconvene was only legitimate because the substance was pre-adjudicated (`:9-13`). Substantively rewriting H1/H2 + family is not that case. Safe path: freeze the procedural charter + rule 6 refinement now; family and exact H1–H3 in a separate M0 freeze under comité discipline — as the logician proposes.
  2. **Canonical-family selection with known terminals is theory-level post-hoc tuning.** Adopting the mathematician's fixed Kruskal box *because* it forces `M1_POISSON_SEPARATION_PROVED` (and rejecting EF *because* it forces degeneracy) is terminal selection by family choice. It is defensible only if the acta records that M1's outcome is pre-known modulo proof (Remark A3 + Prop 3.3) and bars discovery language. NO_POST_HOC_TUNING.
  3. **Seed-draw pinning has a meta-seed hole.** The engineer wants the band-draw procedure ("blind default_rng draw") pinned now. Who seeds the drawer? An unanchored meta-seed permits re-drawing until the band pleases — re-run-on-fresh-seeds at the meta level. Procedure may be pinned only with a pre-committed meta-seed source (e.g., hash of the freeze acta); no actual draw before the future prereg (`contrato:100-101`, `CLAUDE.md:41-42`). RESPECT_SEAL_FREEZE.
  4. Correctly refused by the engineer, endorsed here: no invented seal at freeze — nachonumero has no thresholds to seal, and a seal that seals nothing is decoration (`nachonumero/CLAUDE.md:17-18`). NO_THRESHOLD_LOOSENING has nothing to bite on yet; do not manufacture the appearance that it does.

- Verdict coercion:
  1. **Rule 6 as written is a structural suppressor of negative terminals.** "Un resultado sin figura no es reportable" (`contrato:109`) — terminals like `M0_FAMILY_NOT_SPECIFIABLE`, `M1_OPEN_BLOCKED`, `M3_BLOCKED` have no natural figure; the rule biases the reportable record toward figurable (positive, quantitative) outcomes. The PI restriction is not votable, but its refinement MUST state that failure/INCONCLUSIVE terminals are reportable with a status figure or are exempt — the logician's point, confirmed and sharpened: this is the contract's one asymmetry in PASS-vs-FAIL reporting.
  2. **M3's "resueltos" is an OPEN→resolved collapse waiting to happen.** OP-1.2's precedence rule — "Solo los dos primeros permiten avanzar" (`plan_operativo:253`) — was dropped from the contract's M2/M3 (`contrato:84-92`). As written, `M1_OPEN_BLOCKED + M2_CHARACTERIZATION_OPEN` could be counted "resueltos" and the gate opened. Must be restored explicitly.
  3. **Committee assertion must not pre-adjudicate M2.** The mathematician's "H2 is answered NO, provably" — if entered into the acta as fact — decides `M2_BLINDNESS_PERSISTS` by brief rather than by a committed deterministic document with its figure (rules 4 and 6). The factorization argument (Lemma 2.1, `manuscript_limits_draft.md:272-277`) is real, but "provably" is premature by his own admission: his seven undecided formalization items (ρ common, Vol status, n-quantifier, …) are exactly the hypotheses the proof needs. Record as EXPECTED with anchored sketch; let the M2 artifact adjudicate.

- Premature / over-broad claims:
  1. §0's "masa absoluta M" unqualified (`contrato:11-13`) skirts a prohibited form: N informs about `ρ·V`; mass is identified in units `ℓ=ρ^{-1/d}` and "absolute" is conditional on the continuum identification of ρ (`nachocausal/docs/claim_grammar.md:200-217`, prohibited forms `:222-229`). The physicist's "one smuggled continuum datum" framing is correct and must appear in §1.
  2. H3's "Enunciar y probar" (`contrato:49-50`) over-promises: Theorem 3.2 already quantifies over *any* σ-algebra of patch observables, explicitly including the sprinkled causal set (`manuscript_limits_draft.md:457-470`) — N is such an observable. H3 is a corollary; a future report of it as a new theorem would be a priority over-claim. NO_RECONSTRUCTION_CLAIM is respected by §5 (`contrato:114-121`) — that part survives attack.
  3. The physicist's 1+1-vs-3+1 degeneracy claim is self-tagged [UNVERIFIED]; the mathematician's "exact Poisson Bhattacharyya TV" is a lower bound (`TV ≥ 1−BC`, via `H² ≤ TV`), not exact TV — sound as a bound, mislabeled as exact. Neither may enter frozen text without correction.

- Independent-falsification gate: **Currently failed in prospect.** The mathematician is simultaneously author of the H2-emptiness argument, the H1-certificate replacement, and the canonical M1 family; if the freeze adopts his statements and the same hand later writes M0/M1, author = sole verifier. The acta must assign the no-mixing lemma and the Poisson-TV bound to a verifier distinct from their author, and the contract's M0 should name that requirement. (This session's cross-check: I independently verified the OP-1.3 domain contradiction, the Prop 3.3/3.4 asymmetry, the Remark A3 omission, and the precedence-rule drop against source lines — those four survive.)

- Minimal falsification test: One deterministic, no-data check exposes the worst failure (H1's family-dependence, item 3 above): a committed ~15-line script that, for masses M ≠ M′ at fixed known ρ, computes exactly (i) `Vol_g` of a fixed EF rectangle in 1+1 Schwarzschild EF coordinates (det g = −1 ⇒ equal coordinate areas ⇒ `|λ−λ′| = 0` ⇒ witness-N TV bound = 0) and (ii) `Vol` of a fixed Kruskal box (`16M²·A` vs `16M′²·A` ⇒ `TV(Poi(λ),Poi(λ′)) ≥ 1−exp(−(√λ−√λ′)²/2) > 0`), emitting both numbers and — per rule 6 — one figure of the two Poisson pmf pairs. If the two families give opposite M1 terminals under identical H1 wording, the contract text as drafted is proven non-adjudicable without a frozen family. This is exact computation, not simulation, so it violates neither M1's no-simulation clause nor any seed discipline; it should be M0's first committed artifact, not run in this session.

## 6. Pre-registration verdict

- **Verdict: PASS** (conditioned on freeze-with-amendments, not verbatim freeze — see Reasons)

- **Freeze status:** No threshold or numeric commitment is being made at this step, so there is nothing to freeze prematurely against validation data — correctly so. The contract itself declares `NO CONGELADO / SIN ADJUDICAR` and gates its own freeze on a favorable `/comite` acta in an independent session (`~/nachonumero/docs/contrato_fundacional_borrador.md:3-6`, `:125-126`). That session is this one. What *is* proposed for freeze here is procedural text (channel declaration, hypothesis statements, milestone terminals, method rules) — not a numeric threshold — and §6 explicitly defers the actual threshold/seed seal to a *future* pre-registration ("si M3 llega a GO", contrato:127-128). This is the correct order: freeze scaffolding now, freeze numbers only after M3-GO and a dedicated prereg.

- **Seal integrity:** Confirmed unchanged. `sha256sum nachocausal/thresholds.py` = `6e2c38881234cef48e859096b46f261cfa83ea8a2f6c955cc1dbc42537bfefd4`, matching `~/nachocausal/docs/preregistration_002.md:8` verbatim. `nachonumero/docs/herencia_nachocausal.md:67` correctly disclaims this seal as belonging to "el contrato viejo," so nachonumero makes no claim on it, no reuse, no drift. Nothing in this step touches, re-derives, or re-invokes the sealed nachocausal path.

- **Seed discipline:** No seed band exists yet for nachonumero, and none should — `contrato_fundacional_borrador.md:100-101` (rule 3) correctly defers the "banda virgen propia" to the *future* pre-registration freeze, disjoint from nachocausal's reserved band. `herencia_nachocausal.md:65-66` explicitly excludes nachocausal's virgin band `[2,000,000–2,999,999]` from this repo. Dossier confirms that band remains unburned per `program_closure_note_2026-07-30.md` clause 4. No premature draw, no leakage. (Reproducibility's suggestion to pin the *draw procedure*, not the band values, is good practice but not required for this freeze — pre-committing anything not yet needed is itself a minor discipline risk, and correctly avoided here.)

- **Reporting rule:** Not yet safely symmetric as drafted. Rule 6 says "todo resultado ... se entrega con su gráfica comprometida ... Un resultado sin figura no es reportable" (contrato:105-109). Read literally this applies to all outcomes alike, echoing the binding rule precedent at `nachocausal/docs/preregistration_001_result.md` ("All three outcomes are reported identically... not a licence to re-run... or re-interpret"). But unlike that precedent, rule 6 nowhere states that a negative/blocked terminal (`M1_OPEN_BLOCKED`, `M2_BLINDNESS_PERSISTS`, `M3_NO_GO_THEORY_ONLY`, `M3_BLOCKED`) must still be reported even absent a "clean" figure. As worded, "sin figura no es reportable" is exploitable as a backdoor to withhold an inconvenient negative terminal for lack of a compelling plot, while a positive terminal with a pretty figure sails through — a real reporting-rule asymmetry, not a stylistic nit. This matches the Logician's and Reproducibility's independent flags on the same clause and should be a mandatory amendment before freeze, not a post-freeze patch: rule 6 must state explicitly that the M-code/terminal itself is always reported regardless of figure status, and that "no figure" blocks only supplementary illustration, never the terminal report.

- **Forbidden moves present?** None executed. No post-hoc tuning (no data exists to tune against), no threshold loosening (no threshold exists), no ground-truth leakage (embedding-only-scores rule reasserted at contrato:97, `dev/README.md` separation intact), no re-run-after-peeking (M3 explicitly bars any validation execution before the gate, contrato:88-89: "Hasta esa compuerta, este repo no ejecuta validaciones"), no reconstruction over-claim (§5 explicitly disclaims the horizon-reconstruction reboot, contrato:116-117). One latent risk flagged above (rule 6 asymmetry) is a *design gap to close before freeze*, not a violation that has occurred.

- **Reasons:**
  - Freezing the contract **verbatim** would be procedurally hollow, not merely stylistically imperfect: other roles report the H1 certificate as mathematically vacuous (`f=N` unbounded, violating OP-1.3's domain requirement) and §6's freeze clause as self-contradictory (it claims to freeze a "familia de geometrías" and "enunciados exactos de H1–H3" that the same document defers to M0/leaves as prose, contrato:126-128 vs :56-61, :34-51). A "favorable acta" that ratifies text one already knows is internally inconsistent is not a real adjudication — it manufactures the *appearance* of a completed freeze while the substantive freeze (a coherent, non-vacuous family + H1–H3 statement) would still be pending. That is itself a freeze-discipline problem: it lets a later "fix" masquerade as mere implementation detail rather than the actual first freeze, which risks exactly the kind of retroactive, unaudited rewriting the discipline exists to prevent.
  - There is direct in-repo precedent for the correct remedy: `nachocausal/docs/preregistration_001_addendum.md` records a 4-member review committee returning APPROVE-WITH-CHANGES, with CRITICAL/MAJOR findings incorporated into the same frozen addendum (tagged `[cmte]`) — amendment-then-freeze-in-the-same-act is the established, legitimate pattern in this program's own history, provided the amendments are textually incorporated into the acta and the document, not promised for later.
  - Conversely, `nachocausal/docs/program_closure_note_2026-07-30.md` (~:95-99) explicitly flags `comite_decision_048`'s verdict `RECOMMEND_REVISE_AND_RECONVENE` as only half-executed ("mitad 'revise' ejecutada, mitad 'reconvene' nunca convocada") — a cautionary precedent that a *reconvene* is mandatory only when a verdict's own text demands one. Nothing compels reconvening here if this session's acta textually incorporates the wave-1 amendments now, per the addendum precedent above; but skipping incorporation and freezing bare text, deferring fixes to an unscheduled future edit, would repeat 048's failure mode.
  - M3's one-way gate is structurally sound (typed terminals, contrato:92; "no ejecuta validaciones" bar, contrato:88-89) but "resuelto" is undefined (Logician's finding, independently confirmed by reading contrato:86 — no mapping from M1/M2 terminal codes to gate eligibility exists). An undefined trigger for a one-way gate is a discipline gap: it leaves room for a lenient future reading that waves an ambiguous or negative M1/M2 terminal through to M3. This should be closed by amendment (explicit terminal-code → gate-eligibility table) before freeze, not left implicit.
  - No forbidden move has actually occurred; the amendments on the table are corrections to not-yet-executed scaffolding, not adjustments made in light of validation results — so BLOCK is not warranted on "post-hoc tuning" grounds. PASS is conditioned on: (1) wave-1 amendments (rule 6 symmetry clause, M3 "resuelto" definition, and the substantive H1/H2/§6 fixes from mathematician/logician/physicist) being written into the frozen text in this session's acta, per the `preregistration_001_addendum` precedent, and (2) the acta itself recording the sha256 and virgin-band-unburned confirmations above so the freeze is externally auditable, not merely asserted.

## 7. Literature verdict

| Citation | Claimed by | Status |
| --- | --- | --- |
| manuscript_limits_draft.md ~:271, `P^{order+number}_{g,ρ}` table row | chair/all | CONFIRMED (true line 271, exact text match) |
| manuscript_limits_draft.md §2.3 Lemma 2.1 ~:263-281 | mathematician, logician | CONFIRMED (true lines 273-277, `[PROVED]`, i.i.d. vol_g/vol_g(P) conditional on N=n) |
| manuscript_limits_draft.md Thm 3.1 ~:365-412 | mathematician, physicist, logician | CONFIRMED (true lines 365-402; TV=0 at fixed n on dilation orbit, Φ_s(P) transport, plus scoped 3+1 co-scaling ~404-431) |
| manuscript_limits_draft.md Prop 3.3 ~:507-516 | mathematician, physicist | CONFIRMED (true lines 507-515, exact) |
| manuscript_limits_draft.md Prop 3.4 ~:517-524 | mathematician, physicist | CONFIRMED (true lines 517-523, exact) |
| manuscript_limits_draft.md Thm 3.2 ~:457-484 | mathematician, logician | CONFIRMED (true lines 457-483, σ-algebra language at 464-467, completions agreeing on a neighbourhood of P at 474-475) |
| manuscript_limits_draft.md ~:438-443 (Thm 3.1 "does not say" item 2) | logician, physicist | CONFIRMED (true lines 438-442, "typically distinguishable through cardinality alone at precision ~1/√n", cites Remark A3/OP-1.2 §5) |
| first_witness_pair_candidates.md Remark A3 ~:107-112 | logician | CONFIRMED (true lines 107-112, exact Bhattacharyya affinity and 1/√n precision text) |
| plan_operativo_15_julio_2026.md OP-1.3 :255-267, :269-277 | mathematician, logician | CONFIRMED (true lines 255-278; witness f, TV lower bound, TV_lower_f formula at 266, concentration/multiplicity/n* items at 269-278) |
| plan_operativo_15_julio_2026.md OP-1.2 :228-253 | mathematician, logician | CONFIRMED (true lines 228-253; trichotomy at 231-234, "declarar qué información añade N con rho conocida" at 241, precedence rule at 253) |
| claim_grammar.md ~:196-225 | logician | CONFIRMED (true lines 194-229; fixed_n/order+number defs at 197-198, "N informa sobre el producto rho V; por sí solo no separa rho y V" at 201, ell=rho^(-1/d) at 207-210, prohibited forms at 223-229) |
| Towards black-hole horizons...md ~:135-140, ~:173, ~:195, ~:482 | physicist / mathematician / physicist / physicist | CONFIRMED (t* formula exact at line 140; constant-determinant/density text at 135; "infinite sprinkling is required" verbatim at 173; Hayward-type partition doubt at 195; embedding-based in/out classification at 482) |
| Sorkin_2008...md ~:68 | mathematician, physicist | CONFIRMED (true line 68, exact "Number = Volume" / "Order + Number = Geometry") |
| Bombelli_1987_PhD.md ~:1472 | physicist | CONFIRMED (true line 1472; density "not too different from Planck density", count ~10^240) |
| Libro_basico.md ~:69,80,87,150,176,232,253,264,315,438-446,516 | mathematician | UNCONFIRMED (partial — see notes) |
| thresholds.py :37-41 (BOX_AREA), :21-32 (numpy pin), :131-141 (tau gate) | mathematician / reproducibility | CONFIRMED (BOX_AREA=T_EDGE*R_EDGE=7.2 at true lines 37-41, R_S=0.5 not used in the product; assert_environment at 21-32; GATE_ALPHA=0.01 at 131-141) |
| manuscript_limits_draft.md ~:130-135, ~:214-228, ~:311-315, ~:605-660, ~:877-887, ~:951 | physicist / mathematician | CONFIRMED (all true lines match within a few lines) |
| contrato_fundacional_borrador.md multiple anchors :10-13,:24-30,:34-41,:42-46,:47-50,:56-61,:88-93,:97,:103-104,:106-113,:125-128 | all experts | CONFIRMED (every sub-citation verified verbatim or near-verbatim at the stated or ±1-2 line location) |
| herencia_nachocausal.md :35-46 (no Remark A3) and :65-67 (disowned band/seal) | logician / reproducibility | CONFIRMED (full-text search: "Remark A3" and "first_witness_pair_candidates" appear nowhere in the file; lines 65-67 exactly disown the virgin band and old seal) |

- Notes:
  - **Libro_basico.md citation is only partially confirmed.** Lines 150, 232, 253, 315, 438-446, 516 land essentially exactly on the claimed content (Myrheim/HKMM conformal factor; Number ∼ Spacetime Volume; n ∼ ρcV; δn/⟨n⟩ = 1/√ρcV; Meyer 1988 ordering fraction; Brightwell–Gregory 1991 longest chain). However three anchors drift far beyond tolerance: the formal "locally finite poset" definition is at true line ~190-195 (claimed ~69); the "order invariant" definition is at true line ~413-417 (claimed ~80); the Kleitman–Rothschild count is at true line ~337 (claimed ~87). The underlying facts exist in the document; the specific line anchors for those three items must be corrected to ~190, ~413, ~337 before the freeze cites them.
  - Citation 19 additionally substantiates the logician's point precisely: `herencia_nachocausal.md` §3 lists four citations as the origin of the new contract's seeds but never cites Remark A3 (`first_witness_pair_candidates.md:107-112`) — even though Remark A3 is the more specific and quantitative source for the "N reopens information via cardinality, ~1/√n" claim that motivates H1. A genuine sourcing gap, not a misreading.

## 8. Synthesis

**Recommended direction: freeze WITH the mandatory amendment package E1–E10 below, incorporated
textually in this same act (warden's conditional PASS, per the `preregistration_001_addendum`
APPROVE-WITH-CHANGES precedent), with ONE deliberate exception: the choice of geometry family —
the contract's single largest post-hoc lever (falsifier attack #3) — is NOT chosen in this
session. It is explicitly deferred to a separate M0 freeze under comité discipline, with the
falsifier's minimal falsification test as M0's first committed artifact.** This hybrid honours
both the warden (amendments incorporated now, not promised) and the falsifier/logician (the one
genuinely substantive choice gets its own blind adjudication; no in-session rewrite is frozen
as if it had been reviewed).

Mandatory amendment package (all anchored in §§4–7 above):

- **E1 (H1 certificate).** Delete `f = N` + OP-1.3 as H1's instrument (triple type error:
  domain, range, μ̂-vs-μ). Replace with the deterministic analytic bound
  `TV ≥ 1 − exp(−(√λ−√λ′)²/2)` (Poisson Bhattacharyya/Hellinger), explicitly labelled a **lower
  bound, not exact TV** (falsifier's correction), proved inline at M1, citing Remark A3
  (`first_witness_pair_candidates.md:107-112`) as the in-project prior statement. No discovery
  language for M1 — its outcome is pre-known modulo proof.
- **E2 (H2 restatement).** Replace "interacción orden×número" (formally void by the Lemma 2.1
  factorization) with the OP-1.2 trichotomy: H2 = characterize the volume-matched pairs on which
  fixed-n blindness holds **for all n** (vs some n, vs contiguity), plus the rate/efficiency
  question under near-matched volumes (physicist Amendment 2). The mixture identity
  `TV = Σ_n Poi(μ;n)·TV_n` for equal-mean pairs is recorded as an **expected M0 lemma with
  anchored sketch — not as adjudicated fact** (falsifier, verdict-coercion #3); its proof at M0
  must be verified by a hand other than its author.
- **E3 (H3 downgrade).** "Enunciar y probar" → "registrar como corolario de Thm 3.2"
  (`manuscript_limits_draft.md:457-470` already quantifies over any σ-algebra of patch
  observables, N included), with the proof route being the inherited construction re-derived, not
  the conclusion asserted.
- **E4 (ρ stipulation + claim grammar).** Add to §1: ρ is a fixed constant, **identical across
  both members of every compared pair, and not an element of the parameter space**; record the
  ρ-co-scaling counterexample (ρ ↦ s^{−2}ρ ⇒ joint TV = 0) as the companion remark. Qualify
  "masa absoluta" everywhere as "absoluta dada ρ / en unidades de ℓ = ρ^{−1/d}"
  (`claim_grammar.md:200-217`), and state the physicist's framing: "ρ conocida" smuggles exactly
  one continuum datum, an absolute length unit.
- **E5 (family deferral made explicit + M0 freeze).** §6 is rewritten to declare this contract a
  **procedural charter**: what freezes today is the channel declaration, the amended H1–H3 as
  research questions, milestones/terminals with precedence, and method rules. The geometry
  family, patch-specification rule (geometric vs coordinate-fixed vs co-scaling — three options
  with three different proved outcomes: Prop 3.4, Prop 3.3, Thm 3.1), chart name, and the exact
  theorem statements freeze at a **separate M0 acta** under comité discipline. The acta must
  record the falsifier's reconciliation: Prop 3.3's Kruskal box is coordinate-fixed yet
  mass-sensitive in *total* volume (only its *normalized* law is mass-independent) — the
  physicist's Amendment-1 dichotomy is corrected accordingly.
- **E6 (M3 gate table).** Define "resuelto" by an explicit terminal→gate-eligibility table:
  M3 may open only from {`M1_POISSON_SEPARATION_PROVED`, `M1_SEPARATION_DEGENERATE`} ×
  {`M2_RESIDUAL_CLASS_CHARACTERIZED`, `M2_SCOPED_TO_CANDIDATE_FAMILY`, `M2_BLINDNESS_PERSISTS`};
  any OPEN/BLOCKED terminal bars the gate (restores OP-1.2:253's precedence rule).
- **E7 (rule 6 operational spec — PI rule intact, refined).** (i) The terminal/M-code is
  **always reported regardless of figure status**; "sin figura no es reportable" applies to
  results, and a blocked/negative terminal is reportable with a status figure or an explicit
  figure-waiver line in the report — never suppressible (warden + logician + falsifier,
  unanimous). (ii) Figures are typed: theorem terminals emit a *verification* figure (certified
  bound vs exact quantity on a declared grid) labelled `ILLUSTRATION_NOT_EVIDENCE` pre-M3.
  (iii) Committed series file (CSV/JSON) is the primary auditable artefact; PNG is its rendering;
  `figures/MANIFEST.json` maps figure → generator:line, commit, sha256; `metadata={"Software":
  None}`. (iv) Figures live in `figures/` (verified non-ignored; **no** `!figures/` carve-out —
  falsifier attack #5 — just a one-line reconciliation in `dev/README.md`). (v) Pinned env before
  first figure: dedicated venv, `numpy==1.26.4`, `matplotlib==3.10.8`, Agg backend, hard-fail
  `assert_environment()` on both. (vi) Ground-truth overlays may appear **only** in post-freeze
  scoring figures, never in dev-iteration figures (falsifier's visual-tuning tripwire).
- **E8 (herencia fix).** Add Remark A3 to `herencia_nachocausal.md` §3; correct the three
  drifted `Libro_basico.md` anchors (~190, ~413, ~337) wherever cited.
- **E9 (symbols).** Resolve collisions: patch `D`, manifold `𝓜`, laws `𝒫,𝒬`, one declared mass
  symbol.
- **E10 (governance tooling, bound to a deadline).** `docs/comite/` (this acta), then before the
  **first committed script**: Makefile (`verify-freeze`, `verify-figures`, `audit`,
  `verify-comite`; empty-set targets exit 0), pinned `requirements.txt` + lock, governance skills
  invoked read-only from `~/nachocausal` at `bcd4633` or ported at a pinned commit. Contract
  sha256 recorded in this acta at freeze, not in the contract itself. Seed-band **draw
  procedure** pinned with a pre-committed meta-seed source (hash of the future prereg's freeze
  commit — falsifier's meta-seed fix); no draw before that prereg.

**Ranked alternatives:**
1. Freeze charter + E1–E10 now; family at separate M0 acta (RECOMMENDED — hybrid above).
2. Freeze nothing; full revise-and-reconvene in a fresh session (falsifier's conservative
   option; costs a session and the warden's PASS shows it is not required, since no forbidden
   move occurred and the amendments are pre-execution corrections).
3. Freeze verbatim tal cual (REJECTED unanimously: seals a false statement (H1), a void
   question (H2), and a vacuous §6 — "freeze theater").

**Open disagreements (surfaced, not hidden):**
- **Warden vs falsifier on in-session amendment-then-freeze.** Warden: legitimate per
  `preregistration_001_addendum` APPROVE-WITH-CHANGES precedent, provided amendments are
  textually incorporated now. Falsifier: substantive rewrites frozen without blind review risk
  the 048 pattern. Resolution adopted: incorporate the *verified textual* amendments (E1–E4,
  E6–E9) whose content the committee itself verified against sources this session; defer the one
  *substantive choice* (family, E5) to its own freeze. The falsifier's residual position (option
  2) is preserved above for the PI.
- **Physicist vs mathematician on coordinate-fixed patches.** Physicist's Amendment 1 as written
  ("coordinate-fixed ⇒ mass-independent volume, Props 3.3/3.4") conflicts with the
  mathematician's canonical Kruskal family (coordinate-fixed, total volume ∝ 16M²). Falsifier
  adjudicated against the physicist's blanket phrasing: Prop 3.3 makes only the *normalized* law
  mass-independent. E5 records the corrected statement; the family choice itself stays open for
  M0.
- **Mathematician's "H2 answered NO, provably" vs falsifier's "premature".** Resolution: recorded
  as EXPECTED with anchored sketch (E2); the M0 lemma artifact adjudicates, verified
  independently of its author.
- **Engineer's seed-draw pinning vs warden's "not required now".** Resolution: procedure pinned
  in text with the meta-seed source fixed (E10), no draw executed — satisfies both.

## 9. Next-step spec

**Reversible steps (may be run now if the user asks):**
1. Draft the amended contract text implementing E1–E9 (edit
   `docs/contrato_fundacional_borrador.md` in place, still marked BORRADOR).
2. Draft `dev/README.md` one-line reconciliation and create `figures/`, `provenance/` with
   `.gitkeep` (E7/E10 scaffolding).
3. Update `docs/herencia_nachocausal.md` per E8.
4. Run the acta validator on this brief (`check_comite_brief.py`) — done by the chair before
   filing.

**Committing steps (only on explicit user authorisation):**
1. **The freeze itself:** rename to `docs/contrato_fundacional.md`, banner → `ESTADO: CONGELADO
   (acta 001)`, single commit containing the amended contract + this acta + herencia fix +
   scaffolding; record the frozen file's sha256 in a one-line addendum to this acta in the same
   commit (E10). PASS/FAIL/INCONCLUSIVE of any future milestone reported alike (rule inherited;
   E7.i).
2. **M0 (next scientific step, separate session):** formalize the channel per E2/E5; first
   committed artifact = the falsifier's minimal falsification test (deterministic two-family
   volume/TV-bound computation + its rule-6 figure, `ILLUSTRATION_NOT_EVIDENCE`); M0's lemma
   proofs verified by a hand distinct from their author; family + exact H1–H3 statements frozen
   at a dedicated M0 acta (comité).
3. Optional, PI's call: create the GitHub remote and push (outward-facing).

**Binding rules pre-committed:** no simulations pre-M3; no seed drawn until the future prereg
freeze (meta-seed source = that prereg's freeze-commit hash); nachocausal remains read-only at
`bcd4633`; channel hygiene (`fixed_n` never mixed with `order+number`); negative terminals
reported with the same standing as positive ones, figure or no figure.

**Falsifier's minimal falsification test (included per mandate):** the deterministic two-family
script of §5 (last bullet) — committed as M0's first artifact, not run in this session.

## 10. Verdict

COMMITTEE_DECISION_VERDICT=RECOMMEND_PROCEED_WITH_CAVEATS

Scope of the PROCEED: freeze the contract **with amendment package E1–E10 incorporated in this
act**, family choice explicitly deferred to a separate M0 acta. Not a freeze-verbatim
authorisation. The warden's PASS is conditional on exactly this; a verbatim freeze would void it.

## 11. User sign-off

```text
SIGNED_AND_AUTHORIZED_BY_PI: 2026-07-30
DECISION: "Enmendar y congelar ya" — freeze with amendments E1–E10 incorporated
          in this act; family deferred to the M0 acta (committee option 1).
```

## 12. Freeze addendum (E10 — recorded in the same commit as the freeze)

```text
FROZEN_FILE: docs/contrato_fundacional.md
sha256: 3ef697f9ca7eba2f06dbfdc3a61da1755f7e9ff2336060415529184f4e1d76fa
HERENCIA (post-E8): docs/herencia_nachocausal.md
sha256: 3b13ce045e0a050844803e07ca7a6532e0316d1eb687d101f6820df56d382892
DRAFT_RETIRED: docs/contrato_fundacional_borrador.md (last at commit 02fc034,
sha256 1d1203aff9b748cc356e98b7ad87f918b7621a6e718c61a5df39f68d8de89edd)
```
