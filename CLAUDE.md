# CLAUDE.md

Guidance for working in this repository.

## What this project is

nachonumero is an **identifiability program for the `order+number` channel**:
what a finite causal set sprinkled at *known* density ρ can identify about
Schwarzschild geometry when the observation is the unlabeled order **plus** the
cardinality N. It is the successor contract to `~/nachocausal` (program closed
2026-07-30), opened under the explicit carve-out of that repo's
`docs/program_closure_note_2026-07-30.md` ("Lo que este cierre NO adjudica",
item 2). See `README.md` and `docs/herencia_nachocausal.md`.

## Founding rules (inherited from nachocausal — honor these in any change)

- A guardrail that cannot fail is decoration. Every claim carries verifiable
  backing (file:line, command, commit, citation) or is marked `[UNVERIFIED]`.
- Exploration (`dev/`) and confirmation (validation) are strictly separated.
  Thresholds are anchored to principled bases and frozen before any validation
  data is seen.
- The hidden embedding (ground truth) only scores; it never defines or guides
  the observable.

## New rules specific to this channel

- **Mandatory visualization (PI-imposed, 2026-07-30):** every result — proof
  illustration, numerical exploration, or (post-gate) validation — ships with a
  committed plot of what was actually computed. Numbers alone can say anything;
  a graphical representation shows immediately whether the work means something
  or is nonsense. A result without its figure is not reportable. Lesson learned
  in nachocausal: the program's emptiness only became visible when the PI
  finally plotted the outputs.

- **Channel hygiene:** never mix `fixed_n` and `order+number` statements. Every
  theorem, script, and claim declares its channel explicitly
  (`CHANNEL = fixed_n | order+number`). A result proved in one channel is never
  cited as if it held in the other (nachocausal
  `docs/plan_operativo_15_julio_2026.md` OP-1, task 4).
- **Fresh seeds:** the virgin seed band `[2,000,000–2,999,999]` belongs to
  nachocausal's sealed record and is never used here. This repo declares its own
  virgin band at freeze time, not before.
- **nachocausal is read-only:** it is cited, never modified. Its results enter
  only through `docs/herencia_nachocausal.md` with exact citations.
- **Dimension is a gated decision:** 1+1D work is purely instrumental (WP5
  lesson); it is undertaken only if demonstrably serving the target question,
  and the choice is adjudicated at the M3 gate, not assumed.

## Layout

- `docs/` — founding contract draft (`contrato_fundacional_borrador.md`,
  **DRAFT, not frozen**) and the inheritance ledger
  (`herencia_nachocausal.md`).
- `dev/` — exploration sandbox; generated raw ensembles stay git-ignored.

## Literature library

The causal-set literature library lives in `~/nachocausal/biblioteca/`
(~56 PDFs + notes, derived markdown in `biblioteca/derived-md/`). It is shared
reference material; consult it there, do not copy it here.
