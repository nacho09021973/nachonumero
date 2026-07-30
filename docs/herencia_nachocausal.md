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
