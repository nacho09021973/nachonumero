# Herencia de `nachocausal`

> Registro de qué resultados del programa cerrado `nachocausal` entran en este
> repositorio, con qué estatus y con qué cita exacta. `nachocausal` es archivo de
> solo lectura; nada de lo listado se re-reclama aquí — se **cita**.
>
> Repo origen: `~/nachocausal`, HEAD al cierre `bcd4633`
> ("docs: PI signs program closure, per comité 049 adjudication").

## 1. Autorización de apertura

Este repositorio existe bajo la cláusula explícita de no-adjudicación del cierre:

- `nachocausal/docs/program_closure_note_2026-07-30.md`, sección
  "Lo que este cierre NO adjudica", item 2: el canal `order+number` con ρ
  conocida "es física y lógicamente distinto del programa de reconstrucción de
  horizonte que aquí se cierra (…) Abrirlo, si alguien lo decide, sería un
  contrato nuevo y separado." Este repo es ese contrato.
- Ídem, "Alcance del cierre", cláusula 1: "el canal `order+number` (B1) queda
  expresamente fuera de esta cláusula".

## 2. Resultados heredados como MOTIVACIÓN (no como claims de este repo)

| Resultado | Estatus en origen | Cita | Papel aquí |
|---|---|---|---|
| Teorema 3.1: TV=0 para masa absoluta en canal fixed-n order-only (órbitas de dilatación y co-escalado) | `PROVED_NON_IDENTIFIABILITY` | `manuscript_limits_draft.md` §7.1 | Define la obstrucción que N debe levantar; punto de partida H1 |
| Teorema 3.2: el horizonte de eventos global no es funcional de un parche finito causalmente convexo | `PROVED_NON_IDENTIFIABILITY` | ídem | Límite que N **no** levanta: veta re-abrir el norte de reconstrucción global |
| Teorema 3.8: suelo de localización ~n^{-1/2} en la familia EF regular 1+1 | `PROVED_NON_IDENTIFIABILITY` (rate) | ídem | Plantilla de prueba para suelos en el canal nuevo |
| Teorema 3.9 / Cor 3.10: separación fixed-n por conteo de pares comparables, exponente frontera o/ω | `PROVED_FIXED_N_SEPARATION`; prioridad `PRIORITY_NOT_YET_CERTIFIED` | ídem + `research_program/bibliography/c6_theorem39_priority_audit.md` | Testigo candidato para la parte "order" del canal conjunto |
| Terminales C1–C6 + Page-Shoom (7 localizadores fallidos, mismo obstáculo) | `EMPIRICAL_FAILURE_OF_CLASS_L` | `manuscript_limits_draft.md` §5, §7.1 | Antecedente; ninguna de esas construcciones se re-intenta aquí |
| PASS de prereg-002 (score de volumen futuro, 1+1, in-patch) | `VALIDATED` (con cautelas) | `manuscript_limits_draft.md` §4 | Evidencia de que el canal order-only no es vacío; no transfiere |

## 2b. Resultado 3+1D preexistente — OP-1.1/1.2/1.3 (hallazgo de la sesión M0, acta 002)

**Gap de herencia identificado y corregido en `docs/comite/comite_decision_002_m0-family-and-north-adjudication.md`.**
Hasta esta entrada, esta tabla nunca citaba el paquete `OP-1.1–1.3`
(`research_program/synthesis/`, `research_program/work_packages/`) — un resultado
**3+1D**, adoptado por comité, auditado y sellado, que responde buena parte de
H1 en la dimensión que persigue el norte. Prioridad más severa que la de
Remark A3 (acta 001 E8): no era una omisión de una nota, sino de un paquete de
teoría completo con su propio historial de revisión.

| Fichero | Blob (bcd4633) | sha256 | Estatus en origen | Adoptado por | Auditado por |
|---|---|---|---|---|---|
| `research_program/synthesis/op11_spherical_dual_target.md` | `6a5ce294e23036d5dc1a6a15545158ee384ec75b` | `6d024df0376d701b6c26c061d2c565942ebd3ab19a687f2c480551cae84f3024` | `THEORY_DRAFT / NO_IMPLEMENTATION / NO_RECOVERY_RESULT` | comité 033 | auditor 016 |
| `research_program/synthesis/op12_tv_zero_3p1.md` | `773f8eeecf50216553bf064aa741480f10011f4b` | `0bfb9eeddc9ad14354956a99e522c1ca5b0ed05e7838d31be84c4fe63ac1663f` | `THEORY_DRAFT / SCOPED_CLASSIFICATION / NO_GENERAL_HAUPTVERMUTUNG` | comité 033 | auditor 016 |
| `research_program/work_packages/op13_positive_evidence_protocol.md` | `638bc62d071ddf5a381d8a7ca3a66df346c9a30c` | `60e874813c44ebe31bbed40cde507c18fe8e8e686447d76ca96452553d64fb1b` | `THEORY_DRAFT / FIXED_SAMPLE_DEFAULT / NO_EXECUTION_AUTHORIZED` | comité 033 | auditor 016 |

**Cadena de gobernanza** (verificada en sesión, `comite_decision_002` §2): comité
027→030 (cuatro `RECOMMEND_REVISE_AND_RECONVENE`, convergiendo a un único
defecto de sourcing del coeficiente métrico de Kruskal, ya marcado
`[UNVERIFIED_EXACT_KRUSKAL_NORMALIZATION_LOCAL_SNAPSHOT]` en `op11:32,345`),
luego 031/033 `RECOMMEND_PROCEED_WITH_SCOPED_NEXT_STEP`, declarando
`PHASE_1_THEORY_READY` documental (**no** recuperación 3+1D, **no**
implementación). Sellado en commit `016be8b` ("docs: close phase 1 theory
gate"), confirmado ancestro de `bcd4633` (`git merge-base --is-ancestor`).
Auditado `AUDIT_PASS_WITH_WARNINGS` (auditor 016).

**Contenido citable (op12 §3/§5, resumen; no se reclama como resultado propio):**
sobre una caja nula de Kruskal adimensional × S² completa, co-escalada con la
masa (sector σ y forma λ fijos), las leyes fixed-n del poset coinciden para
todo n y todo M,M'∈I_M (§3); en el canal order+number, `N_M ~ Poisson(ρM⁴μ₁(K_{1,λ}))`
y `TV(...)=0 ⟺ M=M'` (§5) — un iff exacto, no una cota. Alcance cerrado
**solo** para `F_candidate = {Schwarzschild maximal 3+1D, λ fijo, M∈I_M, sector
fijo}` (§7); explícitamente abierto: variar λ; parches no co-escalados con M;
perturbaciones no esféricas; la recíproca (cita Janson arXiv:0902.0306);
BH/WH sin cocientar; contigüidad.

> **⚠️ Contradicción sin resolver dentro del propio `nachocausal` sellado —
> registrada, no resuelta, no es autoridad de este repo resolverla.**
> `nachocausal/docs/manuscript_limits_draft.md:1178` cataloga este mismo target
> como `"Open as new program... not developed here (Fase 3 B1)"`, re-comiteado
> **sin cambios** en el commit `861d5e5` (2026-07-29) — **catorce días después**
> de que `op12` cerrara con el resultado opuesto (iff establecido) en `016be8b`
> (2026-07-15). Ambos commits son ancestros de `bcd4633`. `nachocausal` es
> archivo de solo lectura: esta entrada **cita la contradicción como hecho
> verificado**, no la arbitra. Hasta que `nachocausal` (si alguna vez se
> reabre) o una auditoría de prioridad posterior la resuelvan, ningún texto de
> `nachonumero` debe citar op12 §5 como "sin precedente" ni el `manuscript:1178`
> como "todavía no desarrollado" — ambas serían citas de un lado no resuelto de
> una contradicción sellada. Ver `comite_decision_002` §2 y §6.

**Papel aquí:** motivación y candidato a familia H1/H3 para la adjudicación de
familia — **no congelado**; la propia acta 002 bloqueó su congelamiento hasta
resolver ambigüedad de carta (tres objetos distintos llamados "caja de
Kruskal" en la sesión), convexidad causal no verificada para el objeto
realmente comprometido en `scripts/m0_two_family_test.py`, y esta misma
contradicción de estatus. Pendiente de una segunda sesión M0.

## 3. Semillas del contrato nuevo (dónde estaba ya formulado)

- `manuscript_limits_draft.md` §7.3 (tabla "Open"): "Order+number with known ρ:
  separation of absolute mass — Open as **new program** — OP-1.2 §5: Poisson
  means differ when M differs; not developed here (Fase 3 B1)".
- **Remark A3** (`research_program/models/first_witness_pair_candidates.md:107-112`,
  eco en `manuscript_limits_draft.md:438-442`): la afinidad de Bhattacharyya
  `exp(−(√λ−√λ′)²/2)` para la pareja de Poisson y la precisión `~1/√n` — el
  **núcleo cuantitativo de H1 ya estaba enunciado en nachocausal**. Añadida por
  enmienda E8 del acta 001: M1 se reporta sin lenguaje de descubrimiento y su
  auditoría de prioridad apunta aquí.
- `manuscript_limits_draft.md` notación (§ tabla, línea ~271):
  `P^{order+number}_{g,ρ}` = ley conjunta de orden y N cuando ρ es parte del
  modelo.
- `docs/plan_operativo_15_julio_2026.md` OP-1.2, tarea "declarar qué
  información añade `N` con `rho` conocida"; OP-1, tarea 4 ("definir canales
  `fixed_n` y `order+number` sin mezclarlos").
- `docs/plan_operativo_15_julio_2026.md` OP-1.3: protocolo de evidencia
  positiva por testigo, `TV(P,Q) ≥ |E_P[f] − E_Q[f]|` con certificado
  unilateral `TV_lower_f = max(0, |μ̂_P − μ̂_Q| − radius_P − radius_Q)`.

## 4. Lecciones metodológicas heredadas

1. **El embedding oculto solo puntúa** — nunca define ni guía el observable.
2. **Congelar antes de mirar** — umbrales anclados a bases con principios,
   sellados antes de ver datos de validación; contraejemplos adversariales
   antes de celebrar separaciones.
3. **Terminales tipados** — cada línea de trabajo declara de antemano sus
   estados de salida, incluidos los de fracaso.
4. **1+1D es instrumental** (lección WP5): solo se usa si sirve demostrablemente
   a la pregunta objetivo.
5. **La prioridad bibliográfica se audita, no se presume** — lenguaje de
   novedad absoluta prohibido hasta auditoría específica del teorema.

## 5. Lo que NO se hereda

- Ningún claim de reconstrucción de horizonte (norte abandonado,
  `manuscript_limits_draft.md` §7.2/§7.4).
- La banda de semillas vírgenes `[2,000,000–2,999,999]` (pertenece al registro
  sellado de nachocausal; este repo declarará su propia banda al congelar).
- El sello `thresholds.py sha256 = 6e2c3888…` (es del contrato viejo).
- `Q_trap` v2 (`UNADJUDICATED_AT_CLOSURE` en origen; si alguien lo reabre, es
  otro contrato, no este).
