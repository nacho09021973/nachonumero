# nachonumero

**Identifiability program for the `order+number` channel in causal sets.**

Successor contract to [`nachocausal`](../nachocausal) (closed 2026-07-30,
`docs/program_closure_note_2026-07-30.md`, commit `bcd4633`). This is the **new,
separate contract** that the closure note explicitly authorized as out of its
scope ("Lo que este cierre NO adjudica", item 2): the channel
`order+number` with known sprinkling density ρ.

## The question

`nachocausal` proved (Theorem 3.1, `PROVED_NON_IDENTIFIABILITY`) that in the
**fixed-n, order-only** channel the absolute Schwarzschild mass / horizon radius
is invisible: TV = 0 along dilation and co-scaling orbits. The obstruction is
the loss of absolute scale — exactly the half of the causal-set slogan
*"Order + Number = Geometry"* (Bombelli–Lee–Meyer–Sorkin) that the order-only
contract discarded.

This program asks, in order:

1. **What exactly does N restore?** With ρ known, the cardinality N of a
   sprinkled patch is Poisson with mean ρ·Vol(patch). Formalize the joint law
   `P^{order+number}_{g,ρ}` and prove which of the TV=0 orbits of Theorem 3.1
   are separated by the Poisson mean alone.
2. **What survives volume matching?** Characterize the residual classes where
   volumes coincide: does the fixed-n blindness persist there, or does the
   order×number interplay separate laws that neither factor separates alone?
3. **Only then** (gated decision): whether a recoverability benchmark in the
   new channel is justified, and in which dimension.

This is an identifiability/limits program first. It is **not** a reboot of the
abandoned order-only horizon-reconstruction north (`nachocausal`
`docs/manuscript_limits_draft.md` §7.2/§7.4).

## Status

`CHARTER FROZEN (acta 001, 2026-07-30) — no seeds burned, no validation data seen.`

The founding contract (`docs/contrato_fundacional.md`) was adjudicated by
committee (`docs/comite/comite_decision_001_contrato-fundacional-freeze-adjudication.md`,
`RECOMMEND_PROCEED_WITH_CAVEATS`, amendments E1–E10 incorporated) and frozen as
a **procedural charter**: the geometry family, patch rule, and exact theorem
statements freeze at a dedicated M0 acta, not before.

## Layout

- `docs/` — frozen founding contract, inheritance ledger, `docs/comite/` actas.
- `figures/`, `provenance/` — rule-6 committed figures and run sidecars.
- `dev/` — exploration sandbox (same separation discipline as nachocausal).
