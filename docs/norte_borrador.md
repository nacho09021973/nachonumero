# Norte del programa — BORRADOR (pendiente de adjudicación en el acta M0)

> **ESTADO: BORRADOR / NO ADJUDICADO.** Propuesto por el PI el 2026-07-30. Se adjudica en el
> acta M0 junto con la familia y los enunciados exactos, conforme al charter congelado
> (`docs/contrato_fundacional.md` §6). No enmienda el charter: lo orienta más allá de M3.

## La pregunta maximal

> **¿Qué de Schwarzschild es recuperable con Order + Number (ρ conocida)?**
> Canal: Poisson + orden. Target: masa relativa a ℓ, distancias, posición del parche —
> **no** el horizonte global.

Este norte es B1 elevado a pregunta maximal y con claim grammar limpio. Primer
teorema/experimento: separación de `M` vía `N ~ Poisson(ρ·V(M))` — exactamente el H1/M1 ya
congelado — contrastado con OP-1.2 §5 (`nachocausal/docs/plan_operativo_15_julio_2026.md:241`).

**No reincide en el paquete abandonado.** Respeta los tres límites probados del predecesor:

- **(T1)** ceguera de escala a `N = n` fijo — Thm 3.1 (`manuscript_limits_draft.md:365-402`);
- **(T2)** no-funcionalidad del horizonte global desde un parche finito — Thm 3.2
  (`:457-483`), corolario H3 en este canal;
- **(T3)** suelos de localización `~n^{−1/2}` en familias regulares — Thm 3.8 (`:566-604`).

## Contexto bibliográfico

- **El lema continuo-probabilístico más cercano:** Mathias Braun, *Spacetime reconstruction
  by order and number*, arXiv:2507.01907. **Verificado en sesión** (fetch del abstract,
  2026-07-30): demuestra que las matrices de adyacencia aleatorias inducidas por las
  relaciones cronológicas y muestras i.i.d. de dos espaciotiempos **coinciden en ley si y
  solo si los espaciotiempos son suavemente isométricos**; formaliza probabilísticamente el
  paradigma "order + number = geometry" y confirma una versión débil de la conjetura de
  Bombelli / Hauptvermutung. Publicación en revista **verificada en sesión** (2026-07-30,
  portada del PDF aportado por el PI, open access): *Class. Quantum Grav.* **43** 045015
  (2026); copia en `~/nachocausal/biblioteca/Braun_2026_CQG_43_045015_spacetime_reconstruction_order_number.pdf`.
  **Delimitación:** es reconstrucción
  continua a partir de muestras (igualdad en ley ⟺ isometría), **no** identificación
  paramétrica finita de `(M, posición)` con tasas en una familia Schwarzschild.
- **El hueco frente a la literatura EXTERNA (verificación del PI, 2026-07-30; consistente
  con la nota interna `nachocausal/biblioteca/Novedad bibliografica PW4.md`):** no aparece en
  la literatura abierta un resultado que resuelva o refute la **identificabilidad estadística
  finita** de `M` y la posición del parche en Schwarzschild 3+1 a partir del poset no
  etiquetado + `N` con ρ fija. Los trabajos numéricos sobre Schwarzschild en conjuntos
  causales (He–Rideout 2009; Homšak–Veroni 2024; Eichhorn–Gamito–Stokes 2026) usan el
  embedding para contar moléculas de horizonte o diagnosticar expansión; **no realizan
  inferencia order+number pura sobre parámetros de la geometría** `[status: verificado por
  el PI; re-auditar por teorema bajo regla 5 antes de cualquier claim de prioridad]`.
- **`[re-auditar]` El hueco frente a la literatura INTERNA no está cerrado — corrección de la
  sesión M0 (acta 002, `docs/comite/comite_decision_002_m0-family-and-north-adjudication.md`
  §2/§7).** `nachocausal/research_program/synthesis/op12_tv_zero_3p1.md` §5 (paquete
  `OP-1.1–1.3`, `PHASE_1_THEORY_READY` documental, comité 033, auditor 016 — ver
  `docs/herencia_nachocausal.md` §2b) ya prueba, en 3+1D, sobre una familia co-escalada con la
  masa, un **iff exacto y cualitativo** (`TV=0 ⟺ M=M'`) — sin tasa, sin posición. Y
  `research_program/models/first_witness_pair_candidates.md` Remark A3 ya da la tasa
  `~1/√n` — pero **solo en 1+1D** (`first_witness_pair_candidates.md:18` acota la familia a
  parches 1+1D). Ninguno de los dos, ni juntos, cubre lo que este norte pide: la pareja
  `(M, posición)` **conjunta**, en 3+1D, **con tasa**. Ese triple requisito —
  dimensión 3+1 **y** tasa **y** posición — no tiene precedente interno confirmado. La frase
  "primer teorema" de la Salida A (abajo) queda condicionada a esta precisión; no puede
  reclamarse hasta que la auditoría de prioridad de M1/M2 confirme que ningún fragmento
  adicional del archivo cierra el triple requisito.
- **Deber de la auditoría M0 (regla 5):** comprobar que las técnicas de Braun no producen ya
  la versión finita — su "iff" en ley es el límite cualitativo; el contenido abierto de este
  norte es la versión **finita, paramétrica y con tasa** (`~1/√n`) de ese mismo principio,
  **en la dimensión y con el parámetro de posición que ni op12 §5 ni Remark A3 cubren por
  separado** (acta 002 §5, hallazgo del lógico: son dos ítems abiertos independientes de
  op12 §7 más un tercer ítem — la tasa 3+1D — ausente de §7 por completo).

## Recomendación de adjudicación para el acta M0

Aceptar como norte del programa a partir de M0, con las siguientes precisiones de claim
grammar (para no contaminar el paper de límites del predecesor):

1. **Canal explícito:** poset no etiquetado + cardinalidad `N`, densidad ρ conocida
   (Poisson). `CHANNEL = order+number`, `RHO_STATUS = KNOWN_FIXED_CONSTANT`.
2. **Familia:** Schwarzschild 3+1, parche de forma fija (o familia de formas controlada),
   parámetro `(M, posición)`.
3. **Target:** identificabilidad de `(M, posición)` con tasa `~1/√n`; el horizonte `r = 2M`
   es **objeto derivado, no primitivo**.
4. **Separación estricta del paper de límites order-only:** este norte no reabre
   localizadores de horizonte order-only ni reinterpreta C1–C6 como no-go.

**Ambas salidas son publicables y cierran la pregunta maximal:**

- **Salida A (identificabilidad) — `[re-auditar antes de reclamar "primer"]`:** un teorema
  riguroso finito-estadístico de "Order + Number = Geometry" para una familia de agujero
  negro, con tasa, para la pareja `(M, posición)` conjunta en 3+1D. El lenguaje de novedad
  absoluta ("primer teorema") queda **prohibido hasta que M1/M2 auditen** que op12 §5
  (iff sin tasa, sin posición) y Remark A3 (tasa, pero 1+1D) no cubren ya, juntos o por
  separado, el triple requisito dimensión+tasa+posición (ver nota de arriba y
  `contrato_fundacional.md` regla 5).
- **Salida B (ceguera):** clases de no-identificabilidad sobre los datos intrínsecos
  **completos** de un conjunto causal — un no-go estrictamente más fuerte que el ledger
  C1–C6 del predecesor, porque nada intrínseco puede superar al canal completo.
