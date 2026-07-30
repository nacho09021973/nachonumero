# Comité Decision 002 — M0 family and north adjudication

> Produced by `/comite`. The committee PROPOSES; the user AUTHORISES. The committee never executes
> a one-way or outward-facing action (the blind validation run, a commit/push, anything
> irreversible), never tunes a frozen threshold post-hoc, and never makes a reconstruction claim.
> Guardrails: `NO_RECONSTRUCTION_CLAIM`, `NO_POST_HOC_TUNING`, `NO_THRESHOLD_LOOSENING`,
> `NO_GROUND_TRUTH_LEAKAGE`, `RESPECT_SEAL_FREEZE`.
>
> Second acta of `~/nachonumero`. Convened to close the M0 milestone reserved by acta 001
> (`docs/contrato_fundacional.md` §3/§6): family of geometry, patch rule, chart, exact H1–H3
> statements, and adjudication of the PI-proposed north (`docs/norte_borrador.md`).

## 1. Decision question

Adjudicar el acta M0 de `~/nachonumero`: (1) familia de geometría y papeles para H1/H2, regla
de parche, carta, emparejamiento; (2) enunciados exactos de H1–H3; (3) verificación
independiente de los lemas del dossier de trabajo; (4) adjudicación del norte del programa;
(5) checks abiertos (convexidad causal). Terminal a emitir: `M0_CHANNEL_FORMALIZED` o
`M0_FAMILY_NOT_SPECIFIABLE`.

## 2. Verified state

Facts checked **this session** (2026-07-30), each with its command/file:line.

- `~/nachonumero`: branch `main`, HEAD `fbdf08f`. `git status --porcelain` initially showed
  `figures/MANIFEST.json` and `provenance/m0_two_family_test.json` modified — caused by the
  chair's own read-only re-runs of `scripts/m0_two_family_test.py` while building the dossier.
  Chair ran `git checkout -- figures/MANIFEST.json provenance/m0_two_family_test.json`;
  `git status --porcelain` now empty (clean tree confirmed).
- **Real, unfixed defect in sealed HEAD `fbdf08f`:** `git show HEAD:provenance/m0_two_family_test.json`
  records `"git_commit": "6525d47…", "dirty": true`. `git cat-file -e
  6525d47…:scripts/m0_two_family_test.py` fails — the generator script does not exist at that
  commit. Root cause (falsifier, verified against `scripts/m0_two_family_test.py:186-196`): the
  script reads `git rev-parse HEAD` before its own first commit exists, so any first-commit of a
  generator + its own sidecar structurally records the *parent* commit. A mechanical
  chicken-and-egg defect, not evidence-destroying, but real and unfixed in the frozen record.
- `docs/contrato_fundacional.md` charter constraints re-verified against file text this session
  (symbols, ρ-fixed-constant rule, H1/H2/H3 instrument text, M0 obligations, terminal list at
  `:120,123` — confirmed exactly two legal M0 terminals, no partial/split terminal exists).
- `make verify-freeze && make verify-comite` both pass. **`make verify-figures`/`audit` do NOT
  cross-check `provenance/*.json` or `figures/MANIFEST.json` content against reality** (falsifier,
  verified directly against `Makefile:19-31`: `verify-figures` diffs only PNG/CSV bytes;
  `verify-freeze` pins only two doc hashes) — this is why the dangling-commit defect above passed
  a green `make audit`.
- **nachocausal prior art, newly surfaced this session (chair, then independently re-derived by
  three wave-1 roles):** `research_program/synthesis/op12_tv_zero_3p1.md`
  (`THEORY_DRAFT/SCOPED_CLASSIFICATION/NO_GENERAL_HAUPTVERMUTUNG`) proves, on a co-scaled
  dimensionless-Kruskal null box × full S² (patch defined in `op11_spherical_dual_target.md`),
  fixed sector `σ` + shape `λ`: fixed-n unlabeled-poset laws equal for all `n`, all `M,M'∈I_M`
  (§3, lines ~47-80); order+number joint law `TV=0 ⟺ M=M'` (§5, lines ~105-123,
  `N~Poisson(ρM⁴μ₁(K_{1,λ}))`). Scope explicitly closed only for `F_candidate` (§7, lines
  ~140-166); explicitly OPEN: varying patch shape λ; patches NOT co-scaled with M; non-spherical
  perturbations; the reciprocal (cites Janson arXiv:0902.0306); BH/WH without quotient;
  contiguity. `"No se autoriza usar HKMM para cerrar ninguno de esos puntos"` (confirmed verbatim).
- **Governance history of op11/op12/op13 (chair + literature verifier, cross-checked):** comité
  027→030 (four `RECOMMEND_REVISE_AND_RECONVENE`, converging to one narrow sourcing defect — the
  Kruskal metric coefficient `32M³/r` needing an explicit `[UNVERIFIED_EXACT_KRUSKAL_NORMALIZATION_LOCAL_SNAPSHOT]`
  marker, now present at `op11_spherical_dual_target.md:32,345`; decision 030 §8 states explicitly
  "this is not a mathematical or physical rejection of the conventional coefficient"), then
  031/033 `RECOMMEND_PROCEED_WITH_SCOPED_NEXT_STEP`, declaring documentary
  `PHASE_1_THEORY_READY = DUAL_FAMILY_CLOSED + TV_ZERO_CLASS_SCOPED_TO_CANDIDATE_FAMILY +
  POSITIVE_EVIDENCE_PROTOCOL_PROVED`, with the explicit disclaimer "not estimator existence,
  implementation readiness, convergence, single-instance reconstruction or 3+1D recovery."
  Sealed at commit `016be8b` ("docs: close phase 1 theory gate"), confirmed
  `git merge-base --is-ancestor 016be8b bcd4633` → exit 0 (ancestor of the sealed HEAD used
  throughout the closed program). Audited `AUDIT_PASS_WITH_WARNINGS` (report 016).
- **Real, unresolved contradiction inside nachocausal's own sealed history** (warden, verified):
  `docs/manuscript_limits_draft.md:1178` ("Order+number… Open as new program… not developed here
  (Fase 3 B1)") was re-committed **unchanged** at commit `861d5e5` (2026-07-29) — **fourteen days
  after** op12 closed with the opposite (established-iff) result at `016be8b` (2026-07-15). Both
  `861d5e5` and `016be8b` are ancestors of the final sealed HEAD `bcd4633`
  (`git merge-base --is-ancestor`, both confirmed). nachocausal's own sealed record contains two
  live, contradictory status claims about the same result, neither textually superseding the
  other.
- **Herencia gap** (chair + reproducibility + literature verifier, confirmed by direct grep):
  `nachonumero/docs/herencia_nachocausal.md` cites zero occurrences of `op11`, `op12`, `op13`,
  `spherical_dual_target`, `tv_zero_3p1`, or `positive_evidence_protocol` anywhere in the file; it
  cites only the `plan_operativo_15_julio_2026.md` roadmap task labelled "OP-1.2" (a different
  numbering scheme) and inherits the **stale** "Open" characterization from `manuscript:1178`.
- **Rule-5 exposure** (logician, warden, literature verifier, all independently confirmed):
  `docs/norte_borrador.md` lines ~67-68 ("primer teorema riguroso finito-estadístico de 'Order +
  Number = Geometry'… con tasa") carries unmarked absolute-novelty language; the file's only
  `[re-auditar]`-type marker (lines ~45-46) attaches to a different, earlier bullet about external
  numerical literature, not to this sentence. Literature verifier's cross-check found the claim is
  not merely unmarked but **as literally stated, false**: op12 §5 gives only the qualitative iff
  (no rate anywhere in it); the actual `~1/√n` rate (Remark A3,
  `first_witness_pair_candidates.md:107-112`) is explicitly scoped to 1+1D patches only
  (`first_witness_pair_candidates.md:18`); no 3+1D rate result of any kind pre-existed before this
  session's own derivations.
- **Charter's own flagged-open text, resolved this session:** `docs/contrato_fundacional.md:159-161`
  carries `[UNVERIFIED — derivación a redactar en M3]` on the claim that in 3+1D "el peso r²sinθ
  rompe esa degeneración." Physicist's direct computation (EF/Schwarzschild `(v,r)`/`(t,r)` block
  determinant `=-1`, independent of `M`, exactly as in 1+1D) shows this is **false as speculated**:
  fixed coordinate boxes remain exactly mass-blind in 3+1D too. Confirmed independently by the
  literature verifier (direct computation) and by the falsifier (cross-checked against the
  already-committed EF panel of `scripts/m0_two_family_test.py`, which is mass-independent by
  construction, consistent with this reading). Warden ruling: this resolves a **flagged-open** tag
  the charter itself deferred to M3 — it must be logged as an M0-acta finding, not treated as
  silent authority to rewrite acta-001 prose.
- **Symbol collisions confirmed real** (logician, falsifier, verified against file text): charter
  `λ` = Poisson mean (`contrato_fundacional.md:20-22`) vs op12 `λ` = patch shape vector
  (`op11_spherical_dual_target.md:39-48`, used throughout op12) — same symbol, same imported
  formula, two meanings. Charter `D` = patch vs `op11_spherical_dual_target.md:69,93-103` `D` =
  BH/WH time-reflection duality map (`D²=id`). Charter's `M`-only convention vs
  `manuscript_limits_draft.md:460-461` `(M,g)` = manifold notation, needed to cite Thm 3.2 for H3.
- **Causal convexity: proven for one specific object, unproven/failing for the object actually
  committed.** Zero grep hits for "convex" across `op11_spherical_dual_target.md`,
  `op12_tv_zero_3p1.md`, `op13_positive_evidence_protocol.md` (logician + falsifier, confirmed).
  Mathematician and physicist independently derived (elementary, three-line monotonicity argument
  in null coordinates, confirmed correct by the falsifier as "textbook, not fragile") that an
  axis-aligned `(U,V)`-box × full `S²` is causally convex wherever the double-null metric function
  `F(U,V)>0`. **But** the object actually committed in `scripts/m0_two_family_test.py:44-47` is a
  fixed **`(T,X)`** box, not `(U,V)` — a different, non-null-aligned shape with a timelike
  `X=const` face — and is **not** causally convex, as is the fixed EF rectangle (timelike
  `r=const` face). Falsifier: three distinct objects are all being called "Kruskal box" across
  this dossier (nachonumero's committed `(T,X)` box; op12's co-scaled dimensionless `(U,V)` box;
  the new fixed-numeric `(U,V)` box derived this session) — the chart/patch-rule ambiguity is not
  actually resolved by anything committed today.
- **T4 (Killing/boost-degeneracy) claim: checked, found incomplete as stated.** Physicist proposed
  a new permanent limit — boost `U↦cU,V↦c⁻¹V` is an isometry preserving the order+number law
  exactly. Falsifier's check: the boost preserves the metric and maps any axis-aligned `(U,V)` box
  to a **different** axis-aligned box of the same shape in log-coordinates — it does **not**
  preserve a box specified by fixed numeric bounds `[U1,U2]×[V1,V2]`, which is how every patch
  rule on the table today is phrased. T4 holds only under a not-yet-written boost-covariant
  patch-parametrization convention; it is a real, useful open item for the norte's position
  parameter, not yet an established no-go against any currently-drafted family.
- Auditor gate: no committing step, no new published numeric claim beyond the already-audited M0
  artifact; no `/auditor` re-run required for this documentary session.

## 3. Dossier

- `/home/ignac/nachonumero/docs/contrato_fundacional.md` (frozen charter, acta 001)
- `/home/ignac/nachonumero/docs/m0_borrador.md` (M0 working dossier)
- `/home/ignac/nachonumero/docs/norte_borrador.md` (PI-proposed north, unadjudicated)
- `/home/ignac/nachonumero/docs/herencia_nachocausal.md`
- `/home/ignac/nachonumero/scripts/m0_two_family_test.py`,
  `figures/m0_two_family_test.png`, `figures/m0_two_family_test_series.csv`,
  `provenance/m0_two_family_test.json`, `figures/MANIFEST.json`
- `/home/ignac/nachonumero/Makefile`, `docs/freeze_manifest.sha256`
- `/home/ignac/nachocausal/research_program/synthesis/op11_spherical_dual_target.md`
- `/home/ignac/nachocausal/research_program/synthesis/op12_tv_zero_3p1.md`
- `/home/ignac/nachocausal/research_program/work_packages/op13_positive_evidence_protocol.md`
- `/home/ignac/nachocausal/docs/manuscript_limits_draft.md` (Thms 3.1/3.2/3.8/3.9, Props 3.3/3.4,
  §7 tables, line 1178)
- `/home/ignac/nachocausal/research_program/models/first_witness_pair_candidates.md` (Remark A3)
- `/home/ignac/nachocausal/docs/plan_operativo_15_julio_2026.md` (OP-1.2/OP-1.3 task items)
- `/home/ignac/nachocausal/docs/claim_grammar.md`
- `/home/ignac/nachocausal/docs/comite/comite_decision_027…033` (theory-package review history)
- `/home/ignac/nachocausal/docs/comite/comite_decision_045_candidate-7-1-fixed-n-logical-status.md`
- Braun, *Spacetime reconstruction by order and number*, Class. Quantum Grav. 43 045015 (2026)

## 4. Expert briefs (wave 1 — blind, parallel)

### Reproducibility engineer brief

Stance: keep `m0_two_family_test.py` as the named M0 artifact (charter names it); do NOT replace
with an unverified 3+1D numeric script (Kruskal-normalization marker still open); inherit op12 as
citation only, never re-quote its numbers as nachonumero's own. Found: interpreter field cannot
discriminate venv-vs-system (both report identical numpy/matplotlib versions; charter's "dedicated
venv" pin is unverifiable from the record). Found: freetype version and platform/arch unrecorded —
PNG byte-identity is fragile; CSV should be the hard gate, PNG advisory. Found: MANIFEST's
"generator" field lacks the required line number (charter rule 6.iii). Found: `Makefile` hardcodes
the cross-repo comité-checker path from nachocausal's *working tree* with system python3, not
pinned to `bcd4633` — currently benign (diff empty) but fragile if nachocausal moves. Found:
`make audit` never actually cross-checks MANIFEST/provenance sha256 fields against reality — which
is *why* the dangling-commit defect survived a passing audit. Proposed: `verify-herencia` Makefile
target; minimum-safe-pin schema for inherited rows (repo/path/commit/blob/sha256/section/status-token/adopting-acta/audit-report).
Flagged: adding an op12 herencia row breaks `verify-freeze` unless `freeze_manifest.sha256` and the
M0 acta addendum are updated together — a sequencing dependency, not optional.

### Mathematician brief

Verified op12 §2's coupling proof correct modulo two unstated hypotheses (μ atomless; well-defined
a.e.-pair clause), verified §3's scaling by hand (`μ_M(K)=M⁴μ_1(K_1)` confirmed via independent
derivation in the `(T,X)` chart). Derived an EXACT reduction on the co-scaled family (not just a
bound): `TV(joint) = TV(Poi(λ),Poi(λ'))` identically, since fixed-n laws are IDENTICAL for all n on
this family — proposes upgrading H1 from "lower bound" to "exact identity" on this family, with a
closed-form two-sided rate `Θ(n^{-1/2})`. States "op12 §3/§5 IS Prop 3.3 in disguise, and this is
correct — but not the only available 3+1 family": proposes a THREE-family taxonomy (co-scaled/order-sterile;
fixed-dimensional-coordinate-box/QMD-fails; fixed-corner-diamond/regular-but-1+1D-only-so-far) and
proposes lifting family 3 to 3+1D via a "spherically symmetrized fixed-corner box" with corners
fixed in DIMENSIONAL (not dimensionless) data — states this is `DERIVED_THIS_SESSION`, not in
either repo, and its copula-level lemmas are open. Derives (`DERIVED_THIS_SESSION`) that the fixed
EF rectangle is NOT causally convex, while `(U,V)`-box × full S² IS (three-line monotonicity
proof), hence recommends the H2 patch and the H3 patch cannot be the same object if H2 uses the
EF-rectangle family. Recommends: family (1)=co-scaled Kruskal for H1(exact)+H3; family (3')=new
fixed-corner spherical diamond for H2/M2; family (2)=fixed coordinate box only as computational
fallback, non-convex, flagged. Flags a status contradiction: op12 §5 states `TV=0 ⟺ M=M'` as
established, while `manuscript_limits_draft.md:1178` lists the same target as "Open… not developed
here" — herencia currently inherits the stale "Open" label. Recommends terminal
`M0_CHANNEL_FORMALIZED` conditional on defining (not fully proving) family 3'.

### Mathematical logic brief

Confirms §2's proof structure sound but flags THREE unstated hypotheses (measurability of `≺` as a
subset of `K×K`; μ atomless; `0<μ(K)<∞`) and notes the bijectivity/bimeasurability hypotheses are
NEVER USED in the proof as given (only measurable pushforward-preserving is needed) — calls this
"zero uniqueness content, pure sufficiency". Confirms §3's `φ_a=identity-map` structure means it IS
Prop-3.3-in-disguise, extending that self-diagnosis from 1+1D to 3+1D formally. States §5's iff
does NOT need the Janson reciprocal (a different, unrelated implication) — the "only if" direction
is one line via `N` being an order-invariant sufficient statistic plus injectivity of
`M↦ρM⁴μ₁`; explicitly says "the dossier's framing '§2+§3 entail §5' UNDERSTATES §5's
independence." Flags: §5's iff, read as a claim about the full parameter space `Θ={(g,D)}`, is
FALSE at once (a non-co-scaled patch at `M'` can match volume with the co-scaled patch at `M`) —
so §5's true content is "injectivity of a scalar map," not identifiability of the pair. Maps
norte's "(M,position)" onto TWO INDEPENDENT open items in op12 §7 (varying `λ` keeps §2's
bijection available; non-co-scaled patches DESTROY §2's hypothesis) plus a THIRD unlisted item
(the 3+1D rate lemma, absent from §7 entirely) — says the norte "adds an unlisted third open item…
M0 should name explicitly rather than let it hide inside position." Proves (its own derivation,
self-flagged `[UNVERIFIED — not asserted in any file]`) H1 and H2 CANNOT both be non-vacuous on
the same one-parameter family — calls the two-family split "forced, not stylistic" — but says this
forcing argument ITSELF requires a norte with a genuine two-parameter `Θ=(M,position)`, meaning
"the norte adjudication and the family freeze are not independent decisions" and freezing two
one-parameter families before adjudicating the norte "pre-commits M2 to a family the norte would
supersede." Flags causal convexity as UNPROVEN in either op11/op12/op13 despite being load-bearing
for H3 — offers its OWN unverified derivation as a fix, self-labeled `[UNVERIFIED]`. Flags THREE
symbol collisions: `λ`, `D`, `M`. Flags a rule-5 exposure at `norte_borrador.md:68`'s "primer
teorema riguroso… con tasa" — unmarked absolute-novelty language. Recommends
`M0_CHANNEL_FORMALIZED` CONDITIONAL on four repairs done IN THE ACTA TEXT ITSELF (undefined-primitive
fix, convexity lemma, symbol renaming, op12-vs-manuscript:1178 contradiction resolution) — says
`M0_FAMILY_NOT_SPECIFIABLE` would be correct ONLY if convexity fails for the frozen patch.

### Physicist brief

Independently proves (three-line monotonicity argument, same conclusion as mathematician) that
`(U,V)`-box × full S² IS causally convex in 3+1D Kruskal, with two riders: full-sphere is
essential (angular truncation breaks it), and the criterion needs a DOUBLE-NULL boundary — which
BOTH of nachonumero's own M0-artifact patches (fixed EF rectangle: timelike `r=const` face; fixed
Kruskal `(T,X)` box: timelike `X=const` face) FAIL. States op12 §5 "gives less than it reads":
since order is exactly blind on this family (§3) and `N` only knows `ρ·Vol=ρM⁴μ₁`, "the ruler is
machined from the quantity being measured" — endorses the mathematician's/logician's
Prop-3.3-in-disguise reading independently. Derives a NEW claim, self-labeled "[derived this
session, not in either repo]": a "T4" — exact Killing-time/boost degeneracy (`U↦cU,V↦c⁻¹V`
preserves `r`, `F`, `dUdV`, and the full volume form) — calls this "a new, ρ-proof,
dimension-independent no-go distinct from T1," "predicted by Braun's own iff." States the
ρ-counterexample DOES threaten op12 §5's iff under `(M,ρ)↦(sM,s⁻⁴ρ)` (the `d=4` generalization of
the charter's frozen `d=2` companion remark) — op12 already states this honestly; the charter's
remark needs reading as `ρ↦s⁻ᵈρ` dimension-generally, not amended. **Flags a factual ERROR IN THE
ALREADY-FROZEN CHARTER TEXT**: `contrato_fundacional.md:159-161`'s "[UNVERIFIED]" speculation that
"en 3+1 el peso r²sinθ rompe esa degeneración" is FALSE by direct computation — fixed coordinate
boxes remain exactly mass-blind in 3+1D too. Proposes an F_A (co-scaled Kruskal null box×S², role:
H3 host + degenerate-H1-reference) / F_B (NEW, fixed-EF-corner causal diamond in 3+1D, role: real
H1/H2/position family, status `DEFINED_LEMMAS_OPEN_IN_3+1D`) split — converges independently with
the mathematician's family-3' proposal. States: "if the acta freezes F_A alone as THE H1 family,
the honest terminal is `M0_FAMILY_NOT_SPECIFIABLE` for the norte's target, because F_A structurally
cannot carry a position parameter." Recommends keeping `m0_two_family_test.py` but re-roling it and
captioning that neither of its two patches is causally convex. Proposes a cheap deterministic
falsifiable check for the σ/BH-WH-duality question (self-duality of 3-element unlabeled posets),
`[proposed, not computed]`. Flags that the norte's "1/√n" is ambiguous between "n=expected
cardinality of one patch" (shot-noise reading) vs "n=replicate count" (minimax-floor reading) —
different physics, norte must disambiguate.

## 5. Falsifier attack

- Concrete failure modes:
  - **The charter has no partial-freeze terminal, so "freeze the proved fragment only" is not
    available without a second in-session amendment.** `contrato_fundacional.md:120,123`: the
    only M0 terminals are `M0_CHANNEL_FORMALIZED | M0_FAMILY_NOT_SPECIFIABLE`, and "Habilitante
    para M1: solo `M0_CHANNEL_FORMALIZED` (que incluye el acta M0 de familia)" — the family
    question is bundled into the one enabling terminal by charter text, not left severable.
    Inventing a third, split terminal today is not a reading of the existing charter — it is a
    new charter clause written in-session, repeating exactly the "freeze-with-amendments
    in-session" failure shape acta 001's own falsifier flagged.
  - **F_B/family-3' (the new fixed-corner spherical diamond, `DERIVED_THIS_SESSION`) is precisely
    the acta-001-flagged in-session-rewrite pattern, recurring one level down.** Defining a
    brand-new family, with "copula-level lemmas open" by the mathematician's own admission, inside
    the very acta that is supposed to adjudicate it asks the chair to freeze an object nobody
    outside this session has reviewed.
  - **Recurrence of a previously-named `NO_POST_HOC_TUNING` violation, hiding inside "family
    taxonomy."** Acta 001 already convicted exactly this move once ("Adopting the mathematician's
    fixed Kruskal box *because* it forces `M1_POISSON_SEPARATION_PROVED`… is terminal selection by
    family choice"). The mathematician's current brief does it again in a subtler form: proposing
    the "exact identity" upgrade specifically because the co-scaled family gives a clean closed-form
    rate, while relegating the already-committed `(T,X)` box to "computational fallback, flagged."
  - **On the co-scaled family (F_A), H1 risks becoming tautological.** Op12 §3 states fixed-n poset
    laws are identical for all `M` on this family — the causal-order half of the channel
    contributes zero. If F_A is frozen as *the* H1 host, the norte's Salida A ("primer teorema…
    Order + Number = Geometry") would be false advertising unless the acta text says explicitly
    that F_A's H1 result is order-sterile.
  - **Three non-identical objects are all being called "the Kruskal box" across this dossier.**
    Nachonumero's committed `(T,X)` box (`tv_lower_kr=0.932`); op12 §3's co-scaled, dimensionless,
    null-coordinate `(U,V)` shape; the mathematician's/physicist's newly-proved-convex fixed-numeric
    `(U,V)` box. None of these is the same set. A chart/patch-rule freeze that doesn't pin down
    which is meant has not actually closed the ambiguity the charter demands.

- Ground-truth leakage: N/A at this milestone — pure deterministic geometry, no sprinkling, no
  hidden embedding, confirmed by the script's own docstring and provenance
  (`"deterministic": true, "rng_spec": null`). The M0 figure is captioned
  `ILLUSTRATION_NOT_EVIDENCE`, consistent with acta 001's rule.

- Freeze violations:
  - Family selection by which terminal it produces is a live, unremediated
    `NO_POST_HOC_TUNING` exposure, happening in this dossier's own recommendations, not a
    hypothetical.
  - No re-run-on-fresh-seeds or virgin-seed burn — nothing to violate at this milestone.
  - The dangling provenance commit is real and self-verified, but its severity-equivalence to
    nachocausal comité 032 is an overclaim: root cause is a mechanical first-commit timing gap
    (the generator genuinely exists in sealed HEAD `fbdf08f`, just not at the commit hash printed
    inside its own sidecar), not an evidence-destroying defect of decision-032's kind (an
    ephemeral, non-durable reference absent from the atomic-commit surface). Still needs fixing.
  - `make audit` genuinely never validates provenance/MANIFEST content — confirmed directly against
    `Makefile:19-31`; the dangling-commit defect was structurally unreachable by any committed
    check.

- Verdict coercion:
  - HEAD `fbdf08f`'s "all green this session" framing is true but unscoped in a misleading way:
    none of the three green targets ever inspects `provenance/*.json` for internal consistency.
  - Bundling F_A (proved) and F_B (not proved, not even fully defined) under one
    `M0_CHANNEL_FORMALIZED` recommendation is the clearest verdict-coercion risk in the
    dossier — strengthened here by the charter-text confirmation that there is no legal partial
    terminal to fall back on.
  - No asymmetric reporting found in the wave-1 briefs themselves; the coercion risk is
    structural (terminal vocabulary + closed-list bundling), not any brief hiding a result.

- Premature / over-broad claims:
  - `NO_RECONSTRUCTION_CLAIM`: clean. Nothing claims metric reconstruction or 3+1D recovery.
  - `norte_borrador.md:67-68`'s "primer teorema riguroso… con tasa" is confirmed unmarked
    absolute-novelty language, and — per the literature verifier — worse than initially flagged:
    no 3+1D rate result of any kind pre-existed before this session, so "primer teorema" would be
    true only for work not yet done.
  - The physicist's r²sinθ correction is real and independently checkable, but must land as an
    M0-acta annotation resolving a named open tag, not a silent rewrite of acta-001 prose.
  - "Salida A / Salida B" framing in the norte risks pre-selling a positive result before F_B is
    even defined — a softer, adjacent form of the bundling problem, worth watching at M2, not a
    violation today.

- Independent-falsification gate:
  - **Causal convexity of `(U,V)`-box × full S²: CONFIRMED**, and confirmed as elementary
    (textbook, not fragile) — both agents converging is real convergence, not a shared error. But
    it certifies an object that is **not** the one already committed (`(T,X)`, not `(U,V)`) —
    freezing "fixed Kruskal box" today without disambiguating would silently inherit the wrong one.
  - **T4 (boost degeneracy): PLAUSIBLE, not CONFIRMED as stated.** A boost maps any axis-aligned
    `(U,V)` box to a *different* axis-aligned box, not the same one — it does not preserve a box
    specified by fixed numeric bounds, which is how every patch rule on the table today is
    phrased. True only under a not-yet-written boost-covariant patch convention; log as an open
    item for the norte's position parameter, not an established no-go.
  - **"H1 and H2 cannot both be non-vacuous on one family": plausible, under-examined, and
    load-bearing beyond what's acknowledged** — if true, it also means the family freeze and the
    norte adjudication cannot be validly sequenced as written in `m0_borrador.md` §5's closed list
    (item 1 before item 4).
  - **op12-§5-vs-manuscript:1178 contradiction, and the 14-day-later re-commit: CONFIRMED, both
    directions.** Citing op12 into nachonumero today without nachocausal's own record resolving
    which of its two statements governs is a legitimate rule-5 premature-citation objection,
    independent of everything else.
  - **`convex` absent from op11/op12/op13: CONFIRMED by direct grep, zero hits.** H3's precondition
    is genuinely unaddressed in the cited prior art.
  - **Symbol collision on `D`: CONFIRMED**, not merely asserted — `op11_spherical_dual_target.md:69,93-103`
    uses `D` as the BH/WH duality map, genuinely distinct from the charter's `D`=patch.

- Minimal falsification test: re-run `scripts/m0_two_family_test.py`'s Kruskal panel with the box
  boundaries redefined in true null coordinates — a fixed `U∈[U1,U2], V∈[V1,V2]` rectangle (using
  the existing `kruskal_w` relation to convert), verify volume/`TV_lower` are well-defined and
  finite near `U=0`/`V=0`, and diff its numeric outputs against the already-committed `(T,X)` box.
  Deterministic, no seeds, no new dependency, consistent with rule 6 — would concretely settle the
  chart-naming ambiguity with a number attached before any `M0_CHANNEL_FORMALIZED` is considered.

## 6. Pre-registration verdict

- **Verdict: BLOCK**

- **Freeze status:** What §6 designates for M0 (`contrato_fundacional.md:220`: "Familia, regla de
  parche, carta, emparejamiento, enunciados exactos H1–H3 | acta M0 (comité, sesión propia)") is
  procedurally the right session — but the family actually on the table is not well-defined and
  non-vacuous yet. The only *committed* artifact patches were shown this session to be causally
  non-convex, and causal convexity is load-bearing for H3 (`manuscript_limits_draft.md:463`
  requires a "causally convex" region; `contrato_fundacional.md:86-89` states H3 as that
  corollary). A family whose only committed instantiation fails that precondition is not yet
  freezable as *the* H1/H2/H3 host.

- **Seal integrity:** nachocausal's `thresholds.py` hash confirmed unmodified —
  `sha256 = 6e2c38881234cef48e859096b46f261cfa83ea8a2f6c955cc1dbc42537bfefd4`, matching the
  dossier's citation; untouched. However, "cite, never modify" for op12 is not currently
  satisfiable cleanly: the manuscript/op12 contradiction is real and not a stale pre-op12
  artifact — `manuscript_limits_draft.md:1178` was re-committed unchanged fourteen days *after*
  op12 closed, both ancestors of the final sealed HEAD `bcd4633`. Citing op12 §5 into
  nachonumero's frozen ledger today, without nachocausal resolving which of its own two statements
  governs, imports an unresolved internal contradiction as if settled — exactly the
  "insufficiently-vetted claim" risk rule-5 exists to prevent. `herencia_nachocausal.md:35-37`
  confirmed to quote only the stale "Open" text and cite zero occurrences of op11/op12/op13.

- **Seed discipline:** N/A confirmed — no seeds, no `rng_spec`
  (`provenance/m0_two_family_test.json: "rng_spec": null, "seed_band": null`), no simulation in
  scope; nothing in the wave-1 proposals smuggles a seed-adjacent commitment. Clean.

- **Reporting rule:** Bundling F_A (1+1D/3+1D, patches now shown non-causally-convex, H1 bound
  illustrative-only per script header) with F_B (a session-invented 3+1D construction,
  `DEFINED`/lemmas `OPEN`, unreviewed by anyone beyond its two proposers) under a single
  `M0_CHANNEL_FORMALIZED` terminal would violate the charter's symmetric-reporting intent.
  `norte_borrador.md:1` carries `BORRADOR / NO ADJUDICADO` — nothing over-claimed yet — but
  line ~68's absolute-novelty phrase has no `[re-auditar]` marker, and rule-5
  (`contrato_fundacional.md:181`) explicitly forbids that language before audit. Adjudicating the
  norte in the same sitting as the family is not independent from the reporting-rule question:
  emitting `M0_CHANNEL_FORMALIZED` today would functionally pre-adjudicate the norte's premise
  before the required per-theorem audit runs.

- **Forbidden moves present?**
  - Verdict coercion via terminal bundling: **PRESENT** (proved-illustrative F_A + not-yet-proved
    F_B under one token; norte language riding on an unaudited premise).
  - Ground-truth leakage: NOT PRESENT.
  - Post-hoc tuning / threshold loosening: NOT PRESENT as an executed act, but a live exposure
    (family-choice-by-preferred-terminal) flagged by the falsifier as needing explicit naming.
  - Re-run after peeking: chair's own re-runs were reverted, tree confirmed clean — a procedural
    near-miss, not a violation, but it underscores why the provenance chain must be airtight
    before freezing, and it currently is not.
  - Reconstruction over-claim: latent risk in `norte_borrador.md`'s "Salida A" language if adopted
    verbatim without the `[re-auditar]` tag — not yet realized since the norte is still BORRADOR.

- **Reasons:**
  - `provenance/m0_two_family_test.json`'s `git_commit: "6525d47…"` is unreachable for
    `scripts/m0_two_family_test.py` — verified directly; a broken provenance record cannot be the
    evidentiary base of a freeze acta.
  - H3's causal-convexity precondition is currently unmet by the only committed family
    instantiation; freezing "the family" today would freeze a family that does not yet support H3.
  - `manuscript_limits_draft.md:1178` vs. `op12_tv_zero_3p1.md:105-121` is a live, unresolved
    contradiction inside nachocausal's own sealed history; citing op12 into nachonumero before
    nachocausal's own record resolves it is premature under rule-5.
  - `herencia_nachocausal.md:35-37` cites only the stale side and omits op11/op12/op13 entirely.
  - `norte_borrador.md`'s absolute-novelty phrase lacks the required marker.
  - The charter's own r²sinθ line is already marked `[UNVERIFIED — derivación a redactar en M3]`;
    the physicist's correction supplements a flagged-open item rather than overturning settled
    frozen text — record as an M0-acta finding resolving a deferred tag, not as authority to
    silently rewrite acta-001 prose.
  - Sequencing: the family and the norte are not independent decisions (confirmed by inspection —
    the norte's "Salida A" premise presupposes the family and H2's status); adjudicating both in
    one terminal today is the mechanism by which an unaudited claim would read as settled.

## 7. Literature verdict

| Citation | Claimed by | Status |
| --- | --- | --- |
| `op12_tv_zero_3p1.md` §2 "Lema suficiente general", lines 24-41 | wave-1 (coupling proof, all n) | CONFIRMED |
| `op12_tv_zero_3p1.md` §3 "Orbita de dilatacion Schwarzschild", lines 47-80 | wave-1 (co-scaling proof, TV=0 for all M,M'∈I_M) | CONFIRMED |
| `op12_tv_zero_3p1.md` §5 "Canal order+number con rho conocida", lines 105-123 | wave-1 (TV=0 iff M=M'; ρ unknown ⇒ identifies ρ·M⁴ only) | CONFIRMED |
| `op12_tv_zero_3p1.md` §7 "Alcance exacto", lines 140-166 | wave-1 (scope closed only to F_candidate; HKMM barred from closing open items) | CONFIRMED |
| `op11_spherical_dual_target.md` Kruskal metric lines 24-30, marker line 32, source-list 342-345 | wave-1 (ds² formula + adjacent UNVERIFIED marker + matching source entry) | CONFIRMED |
| `op11_spherical_dual_target.md` K⁺ patch def, lines 39-58; "convex" search | wave-1 (λ vector as stated; zero hits for "convex") | CONFIRMED |
| `op11_spherical_dual_target.md` `prec` definition, lines 79-86 | wave-1 (ambient causality, not patch-internal; FAILED_DATA_CONTRACT for internal alternative) | CONFIRMED |
| `comite_decision_027`/`028`/`029`/`030`, verdict lines 168/163/199/173 | wave-1 (all four RECOMMEND_REVISE_AND_RECONVENE) | CONFIRMED |
| `comite_decision_030` synthesis, lines 129-148 | wave-1 (030 narrows block specifically to Kruskal-coefficient sourcing, not scientific content) | CONFIRMED |
| `comite_decision_031` line 159, `comite_decision_033` line 177 | wave-1 (both RECOMMEND_PROCEED_WITH_SCOPED_NEXT_STEP) | CONFIRMED |
| `comite_decision_033` synthesis, lines 132-142 | wave-1 (PHASE_1_THEORY_READY definition + disclaimer verbatim) | CONFIRMED |
| git commit `016be8b`; `git merge-base --is-ancestor 016be8b bcd4633` | wave-1 (commit exists; is ancestor of sealed HEAD) | CONFIRMED (exit 0) |
| `manuscript_limits_draft.md` line 1178 | wave-1 (row text verbatim, "not developed here (Fase 3 B1)") | CONFIRMED text exists — status contradiction noted below |
| `manuscript_limits_draft.md` Prop 3.3, lines 507-515 | wave-1 (verbatim "the construction is Theorem 3.1 in disguise") | CONFIRMED |
| `nachonumero/docs/herencia_nachocausal.md`, full-text search | wave-1 (zero hits for op11/op12/op13 family) | CONFIRMED |
| `norte_borrador.md` lines 67-68 vs marker at lines 42-46 | wave-1 (phrase exists at 67-68; only marker in doc is at 45-46, attached elsewhere) | CONFIRMED |
| `first_witness_pair_candidates.md` Remark A3 lines 107-112; `manuscript_limits_draft.md` lines 438-442 | wave-1 logician ("cites OP-1.2 §5 in 3+1" for ~1/√n) | UNCONFIRMED — see notes |
| EF metric determinant (self-derived) vs `manuscript_limits_draft.md` 1+1D convention, lines 214-228 | physicist | CONFIRMED |
| `manuscript_limits_draft.md:1178` re-commit at `861d5e5` (2026-07-29), 14 days after `016be8b` (2026-07-15) | warden | CONFIRMED (both ancestors of `bcd4633`) |

- Notes:
  - **Citation `manuscript:1178` vs op12 §5 — apparent status contradiction confirmed as flagged.**
    The manuscript's table literally says the order+number/known-ρ mass-separation problem is
    "Open… not developed here," citing OP-1.2 §5 only as a one-line forward pointer. But op12 §5
    states and closes the result as a proved iff within its scoped family. Documentation-currency
    issue (manuscript predates or wasn't updated after op12's later adoption), not fabrication —
    op12 §5 genuinely exists and genuinely proves more than the manuscript credits it with.
  - **The "OP-1.2 §5 in 3+1" chain is real but weaker than the rate claim it's attached to.**
    `manuscript_limits_draft.md:441` literally reads "(Remark A3, FWP §2; OP-1.2 §5 in 3+1)"
    attached to a `~1/√n` precision sentence. But: (a) OP-1.2 §5 itself proves only the qualitative
    `TV=0 iff M=M'` statement — no rate derivation; (b) the actual `~1/√n` rate computation lives
    in Remark A3, explicitly scoped to 1+1D patches (`first_witness_pair_candidates.md:18`). The
    manuscript bundles a 1+1D quantitative rate with a 3+1D qualitative-only result under one "in
    3+1" label — overstating what pre-existed before this session. No 3+1D rate result of any kind
    pre-existed anywhere before this session's own derivations.

## 8. Synthesis

**Recommended direction: `RECOMMEND_REVISE_AND_RECONVENE`.** This session did not fail to find
science — it found real, valuable, previously-uninherited prior art (op12's 3+1D result) and
generated genuinely new, useful open questions (F_B, T4, the causal-convexity resolution, the
r²sinθ correction). But it is not ready to freeze in one sitting, for reasons every wave-2 role
converges on independently: a real bug in the sealed provenance record, a real unresolved
contradiction inside nachocausal's own sealed history, a real herencia gap larger than the one
acta 001 already flagged once, a chart/patch-rule ambiguity across three different objects all
called "the Kruskal box," a causal-convexity precondition unmet by anything actually committed,
and — the falsifier's sharpest point — no legal charter mechanism for a partial freeze, so
bundling a proved fragment with a same-session-invented, unproved one is not an option the acta
can quietly choose around.

This is not a failure mode unique to nachonumero. nachocausal's own OP-1.1–1.3 package (the very
thing this session discovered and wants to inherit) took **four** rounds of
`RECOMMEND_REVISE_AND_RECONVENE` before a fifth/sixth session could responsibly say
`PHASE_1_THEORY_READY`. A first M0 pass returning REVISE_AND_RECONVENE is house-consistent
discipline, not an anomaly.

**Ranked alternatives:**
1. `RECOMMEND_REVISE_AND_RECONVENE` (RECOMMENDED) — fix the concrete, enumerated defects below
   (mostly mechanical/documentary), then reconvene a fresh M0 acta with cleaned inputs, reviewing
   blind.
2. `RECOMMEND_DO_NOT_PROCEED` — rejected: nothing here is a dead end; every defect found has a
   named, concrete fix, and the underlying science (op12's 3+1D result, the convexity proof) is
   real and worth keeping.
3. Freeze `M0_CHANNEL_FORMALIZED` today, F_A only, F_B/H2/norte explicitly deferred — rejected:
   the charter has no partial-freeze terminal (falsifier, confirmed against `:120,123`); this
   would require a fresh charter amendment authored and frozen in the same sitting that motivates
   it, repeating the exact pattern the falsifier flagged.

**Open disagreements (surfaced, not hidden):**
- **Mathematician/physicist (propose F_B, recommend conditional `M0_CHANNEL_FORMALIZED`) vs.
  falsifier/warden (F_B's in-session invention is itself the acta-001 failure pattern recurring).**
  Resolution adopted: F_B is recorded below as a **named, promising open construction** for the
  next M0 session to review blind — not frozen today. Its proposers' own self-labels
  (`DERIVED_THIS_SESSION`, "lemmas open") already concede the falsifier's point.
- **Physicist (T4 is "a new no-go") vs. falsifier (T4 holds only under a redefinition of the patch
  rule that doesn't exist yet).** Resolution: T4 is recorded as an **open item for the norte's
  position parameter**, not an established limit alongside T1–T3.
- **Logician (self-flagged) "H1 and H2 forced onto different families" vs. no independent second
  check of that specific claim.** Resolution: recorded as a **load-bearing conjecture for the next
  session to verify**, with the falsifier's sharpening that it also reorders `m0_borrador.md` §5's
  closed list (norte before, or jointly with, family — not strictly after).
- **Mathematician (upgrade H1 to an "exact identity" on the co-scaled family) vs. falsifier (this
  is family selection by preferred terminal, recurring under new packaging).** Resolution: the
  mathematical content (the identity, when true) is preserved as a candidate finding; the *choice*
  of whether F_A is *the* H1 family is explicitly left to the next session, argued on convexity
  and non-tautology grounds, not on which result is cleaner.

## 9. Next-step spec

**Reversible steps (may be run now if the user asks — all documentary/mechanical, no science
frozen):**
1. Fix the dangling provenance defect: regenerate `provenance/m0_two_family_test.json` in a
   follow-up commit (or special-case first-commit provenance to record the pending/parent commit
   honestly rather than a stale hash), then re-run `make verify-figures`/`audit`.
2. Add `op11_spherical_dual_target.md`/`op12_tv_zero_3p1.md`/`op13_positive_evidence_protocol.md`
   to `docs/herencia_nachocausal.md` with the minimum-safe-pin schema the reproducibility engineer
   proposed (repo/path/commit `016be8b`/blob/sha256/section/status-token/adopting-acta 033/audit
   report 016), **explicitly flagging the manuscript:1178-vs-op12§5 contradiction as unresolved in
   the source repo** rather than silently picking a side.
3. Amend `docs/norte_borrador.md` line ~68: strike or condition "primer teorema… con tasa" on the
   pending theorem-level audit; add a `[re-auditar]` marker; narrow the gap-claim to the *joint*
   pair (M, position) with rate, naming op12 §5 + Remark A3 as partial internal prior art already
   covering the M-only, no-rate and the 1+1D-rate, no-3+1D halves respectively.
4. Add an M0-acta annotation to `contrato_fundacional.md:159-161` recording the physicist's r²sinθ
   finding as resolving the flagged `[UNVERIFIED]` tag (fixed coordinate boxes remain mass-blind
   in 3+1D too) — framed as an M0 finding closing a deferred item, not a rewrite of acta-001 text.
5. Run the falsifier's minimal falsification test: redefine the Kruskal panel in true null
   `(U,V)` coordinates, verify finiteness near `U=0`/`V=0`, diff against the committed `(T,X)`
   box's numbers, and caption both existing panels as non-causally-convex.
6. Resolve the symbol collisions (`λ`, `D`, `M`-vs-manifold) with a translation table before any
   op12 text is quoted verbatim into nachonumero prose.
7. Add a `verify-herencia` Makefile target and extend `verify-figures`/`audit` to actually check
   `provenance/*.json` / `figures/MANIFEST.json` content against reality, per the reproducibility
   engineer's finding that they currently do not.

**Committing steps (only on explicit user authorisation, and only after the above are done and
reviewed):**
1. A **second M0 acta**, convened fresh, reviewing the corrected herencia, the corrected norte
   draft, the disambiguated chart, and the causal-convexity finding **blind** — i.e., without the
   session that produced the fixes also being the session that freezes them. This mirrors
   nachocausal's own OP-1.1–1.3 precedent (four review rounds before adoption).
2. Only that second acta may emit `M0_CHANNEL_FORMALIZED` or `M0_FAMILY_NOT_SPECIFIABLE`.
3. F_B (or whatever family the next session settles on for H2/position) is *defined* as a
   candidate in the interim, but its lemmas remain open — no simulation, no numeric H2 claim, no
   discovery language, until that family is itself frozen and audited.

**Binding rules pre-committed:** no seeds, no simulations before M3 (unchanged); nachocausal
remains read-only, cited never modified; the manuscript:1178-vs-op12§5 contradiction is
nachocausal's own internal inconsistency and is out of nachonumero's authority to resolve — only
to cite honestly as unresolved; no `M0_CHANNEL_FORMALIZED` is emitted this session.

**Falsifier's minimal falsification test (included per mandate):** the `(U,V)`-vs-`(T,X)` Kruskal
disambiguation script — deterministic, no seeds — listed as reversible step 5 above.

## 10. Verdict

COMMITTEE_DECISION_VERDICT=RECOMMEND_REVISE_AND_RECONVENE

## 11. User sign-off

```text
SIGNED_BY_PI: 2026-07-30
DECISION: "Aplicar las correcciones ahora" — execute the seven reversible steps of
          §9 in this same session (documentary/mechanical only; verdict in §10
          stands unchanged; no M0 terminal emitted; family/norte NOT frozen).
```

## 12. Addendum — reversible fixes applied same session (2026-07-30)

All seven items are documentary/mechanical, consistent with §9's "reversible steps"
list; none freezes the family, the norte, or an M0 terminal. Chair-executed, recorded here
for the second M0 session to review:

1. **Provenance defect fixed** (two-step commit pattern, per the falsifier's suggested
   fix): `scripts/m0_two_family_test.py`'s and `scripts/m0_kruskal_uv_disambiguation.py`'s
   `provenance/*.json` and `figures/MANIFEST.json` entries were regenerated in a follow-up
   commit *after* both generator scripts were already committed, so
   `git_commit_at_generation` now correctly resolves. `scripts/verify_provenance.py` +
   `make verify-provenance` added to catch any recurrence; wired into `audit`.
2. **Herencia gap closed**: `docs/herencia_nachocausal.md` §2b added, citing
   `op11_spherical_dual_target.md` / `op12_tv_zero_3p1.md` /
   `op13_positive_evidence_protocol.md` with the minimum-safe-pin schema (blob + sha256 at
   `nachocausal@bcd4633`, adopting acta 033, auditor 016), **explicitly flagging** the
   `manuscript:1178`-vs-`op12§5` contradiction as unresolved in the source repo rather than
   silently picking a side. `scripts/verify_herencia.py` + `make verify-herencia` added to
   re-check the pinned hashes against nachocausal on every audit; **confirmed passing this
   session** (3/3 files match `nachocausal@bcd4633` exactly).
3. **Norte amended**: `docs/norte_borrador.md` — struck the unmarked "primer teorema…"
   absolute-novelty claim, added a `[re-auditar]` block naming exactly what op12 §5 and
   Remark A3 do and do not cover (qualitative-3+1D-no-rate vs. quantitative-1+1D-only), and
   conditioned Salida A on that audit.
4. **Charter annotation** (not a rewrite): `docs/m0_annotations.md` created, resolving the
   `contrato_fundacional.md:159-161` `[UNVERIFIED]` r²sinθ tag with the physicist's finding
   (cross-verified independently by the literature verifier and falsifier). The frozen
   charter file's bytes are **unchanged** — `sha256(contrato_fundacional.md)` still
   `3ef697f9ca7eba2f06dbfdc3a61da1755f7e9ff2336060415529184f4e1d76fa`, matching acta 001 §12.
5. **Falsifier's minimal test executed**: `scripts/m0_kruskal_uv_disambiguation.py` — the
   committed `(T,X)` box (not causally convex, `TV=0.932164939320`, exact match to the
   sealed value) diffed against a new, causally-convex `(U,V)` box (`TV=0.940214600757`).
   Finiteness confirmed near `U→0` and `V→0` (`e^{-w}/w → 1/e`, finite) on the full
   quadrature grid and at explicit spot checks. Neither object is frozen as *the* H1/H3
   family — the test gives the chart-naming ambiguity a number, per §5's mandate.
6. **`docs/m0_borrador.md` updated**: records this acta's outcome, the three-Kruskal-box
   disambiguation table (§4c), the op12 finding's non-decisive role (§4b), F_B recorded as
   a **named, not-frozen** candidate (§4d, per the falsifier's objection to freezing it
   in-session), and the symbol-collision translation table (§4e).
7. **`docs/freeze_manifest.sha256` updated**: `herencia_nachocausal.md` hash changed from
   `3b13ce04…` (acta 001) to `62b371de612c0b06f6c44ecbd1cc504ed3ace16e9ecf3f65866f93582d841fc3`
   (this addendum) — the only frozen-manifest file touched; `contrato_fundacional.md`'s hash
   is unchanged, confirming the charter itself was not edited.

```text
POST_FIX_STATE (chair-verified, this session):
make verify-freeze     -> OK (both files match updated manifest)
make verify-comite     -> BRIEF_CHECK=PASS (actas 001, 002)
make verify-figures    -> OK (both scripts, byte-identical regeneration)
make verify-provenance -> OK (2 entries checked, no dangling references)
make verify-herencia   -> OK (3 inherited files re-checked against nachocausal@bcd4633)
make audit             -> OK
```

**What remains for the second M0 session (unchanged from §9):** the family decision itself
(H1/H3 host, H2/position host — F_B or otherwise), the exact H1–H3 statements, and the norte
adjudication. None of that was decided by this addendum.
