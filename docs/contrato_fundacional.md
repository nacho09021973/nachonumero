# Contrato fundacional — CONGELADO

> **ESTADO: CONGELADO (charter procedimental).**
> Adjudicado por `docs/comite/comite_decision_001_contrato-fundacional-freeze-adjudication.md`
> (`RECOMMEND_PROCEED_WITH_CAVEATS`), autorizado por el PI el 2026-07-30. Incorpora el paquete
> de enmiendas E1–E10 del acta. Base: borrador en commits `4f34c8f` + `02fc034`.
> El sha256 de este fichero congelado queda registrado en el addendum del acta (no aquí:
> un fichero no puede contener su propio hash).
>
> **Naturaleza del congelamiento (E5).** Lo que congela HOY este documento: la declaración de
> canal, las hipótesis H1–H3 enmendadas *como preguntas de investigación*, los hitos M0–M3 con
> terminales y regla de precedencia, y las reglas de método. Lo que NO congela y se difiere al
> **acta M0** bajo disciplina de comité: la familia de geometrías, la regla de especificación
> de parche, la carta (chart) y los enunciados exactos de los teoremas. Razón (acta 001, ataque
> del falsificador #3): la elección de familia decide por sí sola el terminal de M1, y por eso
> recibe su propia adjudicación ciega en vez de elegirse en la misma sesión que la redactó.

## Convenciones de símbolos (E9)

Parche: `D`. Leyes de probabilidad: `𝒫, 𝒬`. Masa (único uso de la letra): `M`, con
`τ = r_s = 2M` cuando se herede esa convención. Media de Poisson: `λ = ρ·Vol_g(D)`.

## 0. Pregunta central

> Con densidad de sprinkling ρ **conocida y fija**, ¿qué información sobre la geometría de
> Schwarzschild — empezando por la masa **absoluta dada ρ, es decir, en unidades de
> ℓ = ρ^{−1/d}** — es identificable a partir de la ley conjunta del orden causal no etiquetado
> y la cardinalidad N de un parche, que no lo era en el canal fixed-n order-only?

Formalmente: caracterizar separación e igualdad de leyes para `P^{order+number}_{g,ρ}`
(notación de `nachocausal/docs/manuscript_limits_draft.md:271`), donde la observación de un
parche `D` sprinkleado en `g` es el par `(orden no etiquetado, N)` y `N ~ Poisson(ρ·Vol_g(D))`.

La cualificación "dada ρ" es obligatoria en todo claim de este repo: `N` informa sobre el
producto `ρ·V` y por sí solo no separa `ρ` y `V` (`nachocausal/docs/claim_grammar.md:201`).
"Masa absoluta" sin cualificar es una forma prohibida.

## 1. Declaración de canal (regla de higiene) y estatuto de ρ (E4)

```text
CHANNEL = order+number
RHO_STATUS = KNOWN_FIXED_CONSTANT
```

- ρ es una **constante fija, idéntica en ambos miembros de toda pareja comparada, y NO es un
  elemento del espacio de parámetros**. Sin esta estipulación H1 es falsa — observación
  companion congelada aquí (acta 001, lógico): extendiendo la órbita de dilatación del
  Teorema 3.1 con el co-escalado `ρ ↦ s^{−2}ρ`, el producto `ρ·Vol` es invariante, las
  marginales de N coinciden y la ley conjunta coincide: TV = 0 también en este canal.
- "ρ conocida" es físicamente defendible (ρ = ℓ^{−d} como constante de la naturaleza en teoría
  de conjuntos causales) pero introduce exactamente **un** dato del continuo: una unidad
  absoluta de longitud. Ningún claim puede leerse como más que "N aporta el volumen en
  unidades de ℓ^d".
- Nota estructural (a formalizar en M0): `N = |C|` es un invariante de orden; el canal no
  añade una σ-álgebra nueva — `P^{order+number}_{g,ρ}` es la ley no condicionada, y lo que
  cambia frente a `fixed_n` es el **condicionamiento**, no la observabilidad.
- Todo enunciado, script y claim declara su canal. Un resultado del canal `fixed_n` nunca se
  cita como si valiera aquí, ni al revés. Mezclar canales es un error de contrato.

## 2. Hipótesis de trabajo (enmendadas por acta 001)

- **H1 (separación por media de Poisson — E1).** Para parejas cuyo transporte de parche hace
  `λ ≠ λ′` (el emparejamiento exacto se congela con la familia en M0), vale la cota
  determinista

  ```text
  TV(𝒫, 𝒬) ≥ 1 − exp(−(√λ − √λ′)²/2)
  ```

  (afinidad de Bhattacharyya de dos Poisson; **cota inferior, no TV exacta**; se demuestra
  inline en M1, sin muestreo). La escala de separación correcta es `|Δλ|/√λ`, no `|Δλ|`.
  **Prioridad interna:** el contenido cuantitativo ya existe en nachocausal como Remark A3
  (`research_program/models/first_witness_pair_candidates.md:107-112`); M1 se reporta sin
  lenguaje de descubrimiento — su resultado está pre-conocido módulo prueba, condicionado a
  la familia.
  El instrumento anterior del borrador (`f = N` + certificado OP-1.3) queda **retirado** por
  triple error de tipo (dominio `Ω_n`, rango `[0,1]`, μ̂ vs μ — acta 001 §4).
- **H2 (la pregunta real — E2).** Identidad de mezcla (lema M0 esperado, con verificador
  independiente del autor): para parejas de media igual,
  `TV(𝒫, 𝒬) = Σ_n Poi(μ; n) · TV(𝒫_n, 𝒬_n)` — **no existe término de interacción
  orden×número**. La pregunta abierta que sobrevive, en el vocabulario de la tricotomía
  OP-1.2 (igualdad a un n / para todo n / contigüidad asintótica; la operativa es "para todo
  n"): **caracterizar las parejas con volumen igualado sobre las que la ceguera fixed-n vale
  para todo n** (el Teorema 3.1 solo da ceguera en parejas cuyos volúmenes *difieren*), más
  la pregunta de tasa/eficiencia cuando los volúmenes están solo aproximadamente igualados.
- **H3 (límite permanente — E3).** El horizonte de eventos global no es funcional de un
  parche finito **tampoco en este canal**: es **corolario del Teorema 3.2** (que cuantifica
  sobre cualquier σ-álgebra de observables del parche, N incluida). Se **registra como
  corolario** re-derivando la construcción heredada; no se enuncia como teorema nuevo.

## 3. Hitos y terminales tipados

**Regla de precedencia (E6, hereda OP-1.2:253):** solo los terminales listados como
habilitantes permiten avanzar; cualquier terminal OPEN/BLOCKED cierra el paso al hito
siguiente hasta resolverse o hasta decisión de comité.

### M0 — Formalización del canal y congelamiento de familia

Contenido: formalizar `P^{order+number}_{g,ρ}` y la identidad de mezcla (lema H2, verificador
≠ autor); enunciar el lema de no-mezcla **corregido** (el canal `fixed_n` se recupera por
**condicionamiento** en N=n — Lemma 2.1 heredada —, no por proyección; la implicación es
unidireccional: TV conjunta = 0 ⇒ TV fixed-n = 0 c.t.p., y no al revés); **congelar en acta
M0 propia**: familia de geometrías, regla de parche, carta, emparejamiento de H1 y enunciados
exactos de H1–H3.

Registro obligatorio de la disyuntiva ya probada (reconciliación del acta 001): rectángulo EF
fijo ⇒ volumen independiente de la masa ⇒ N ininformativo (Prop 3.4); caja de Kruskal fija ⇒
ley normalizada independiente de la masa pero volumen total ∝ 16M² ⇒ N lo porta todo
(Prop 3.3 — solo la ley *normalizada* es independiente de la masa, no el volumen total);
órbita de dilatación ⇒ el volumen difiere solo porque el parche co-escala (Thm 3.1). La
geometría sellada de nachocausal (`BOX_AREA` independiente de `R_S`) es el caso ininformativo
y **no puede reutilizarse** para H1.

**Primer artefacto comprometido de M0** (test mínimo del falsificador, acta 001 §5): script
determinista que computa exactamente, para M ≠ M′ y ρ fija, los volúmenes y la cota de TV en
las dos familias (EF fijo: cota 0; Kruskal fijo: cota > 0), emitiendo números + fichero de
serie + figura regla-6 (`ILLUSTRATION_NOT_EVIDENCE`). Cálculo exacto, no simulación.

```text
M0_CHANNEL_FORMALIZED | M0_FAMILY_NOT_SPECIFIABLE
```

Habilitante para M1: solo `M0_CHANNEL_FORMALIZED` (que incluye el acta M0 de familia).

### M1 — Qué separa N solo (H1)

Teorema de separación con la cota analítica de H1 sobre la familia congelada en M0. Análisis
determinista; sin datos de validación; sin lenguaje de descubrimiento (Remark A3 citada).

```text
M1_POISSON_SEPARATION_PROVED | M1_SEPARATION_DEGENERATE | M1_OPEN_BLOCKED
```

### M2 — Clases residuales de volumen igualado (H2)

Caracterizar (o acotar a la subfamilia candidata) las clases de equivalencia de "misma ley
conjunta" **sobre el espacio de parámetros Θ = {(g, D)}** con volumen igualado, en el sentido
"para todo n" de la tricotomía OP-1.2. Vía analítica (nivel cópula, estilo Thm 3.8), nunca
computando TV sobre clases de isomorfismo.

```text
M2_RESIDUAL_CLASS_CHARACTERIZED | M2_SCOPED_TO_CANDIDATE_FAMILY |
M2_BLINDNESS_PERSISTS | M2_CHARACTERIZATION_OPEN
```

### M3 — Compuerta (GO/NO-GO empírico y dimensional)

**Tabla de elegibilidad (E6) — "resuelto" significa exactamente esto:** M3 solo puede abrirse
desde

```text
M1 ∈ {M1_POISSON_SEPARATION_PROVED, M1_SEPARATION_DEGENERATE}
  × M2 ∈ {M2_RESIDUAL_CLASS_CHARACTERIZED, M2_SCOPED_TO_CANDIDATE_FAMILY, M2_BLINDNESS_PERSISTS}
```

Cualquier terminal OPEN/BLOCKED en M1 o M2 **cierra** la compuerta. En M3 se decide por
comité si un benchmark de recuperabilidad está justificado, en qué dimensión y con qué
pre-registro. Advertencia física registrada (acta 001, físico): 1+1D es *más* degenerado para
order+number que para order-only (densidad de volumen coordenada exactamente uniforme,
det g = −1); en 3+1 el peso r²sinθ rompe esa degeneración `[UNVERIFIED — derivación a
redactar en M3]`. 1+1D no es el default; es admisible solo como plantilla de prueba.
Hasta esta compuerta, **este repo no ejecuta validaciones ni simulaciones**.

```text
M3_GO_BENCHMARK | M3_NO_GO_THEORY_ONLY | M3_BLOCKED
```

## 4. Reglas selladas de método

1. El embedding oculto solo puntúa; nunca define ni guía observables.
2. `dev/` (exploración) y validación estrictamente separados; umbrales congelados antes de
   ver datos de validación.
3. Semillas: banda virgen propia, declarada en el congelamiento del futuro pre-registro,
   disjunta de la banda reservada de nachocausal `[2,000,000–2,999,999]`. **Procedimiento de
   extracción pineado desde ya (E10):** una única extracción ciega
   `numpy.default_rng(META_SEED).choice(...)` bajo el numpy pineado, con
   `META_SEED = int(hash_del_commit_de_congelamiento_del_prereg[:16], 16)` — la meta-semilla
   queda anclada a un hash que no existe hasta el congelamiento, de modo que no puede
   re-extraerse hasta que guste. Ninguna extracción antes de ese pre-registro.
4. Toda cifra publicada es salida literal de un script determinista comprometido.
5. Prioridad bibliográfica: se audita por teorema; sin lenguaje de novedad absoluta antes de
   auditoría. Para M1 el objetivo de auditoría es explícito: Remark A3.
6. **Visualización obligatoria (impuesta por el PI, 2026-07-30; espec. operativa E7):**
   1. Todo resultado se entrega con su gráfica generada por el mismo script determinista que
      produce los números. **El terminal/código-M se reporta SIEMPRE, con o sin figura**: un
      terminal negativo o bloqueado es reportable con una figura de estado o con una línea
      explícita de exención de figura — "sin figura no es reportable" aplica a los
      *resultados*, jamás suprime un terminal. Fracaso, NO-GO e INCONCLUSIVE se reportan con
      el mismo rango que los éxitos.
   2. Figuras tipadas: los terminales de teorema (M0–M2) emiten figura de *verificación*
      (cota certificada vs cantidad exacta sobre una rejilla declarada), etiquetada
      literalmente `ILLUSTRATION_NOT_EVIDENCE` antes de la compuerta M3.
   3. El **fichero de serie comprometido** (CSV/JSON) es el artefacto auditable primario; el
      PNG es su render. `figures/MANIFEST.json` mapea figura → script generador:línea,
      commit, sha256 (figura y serie). `savefig(..., metadata={"Software": None})`.
   4. Las figuras comprometidas viven en `figures/` (ruta no ignorada). `dev/` mantiene sus
      salidas crudas git-ignoradas; ver `dev/README.md`.
   5. Entorno pineado antes de la primera figura: venv dedicado, `numpy==1.26.4`,
      `matplotlib==3.10.8`, backend Agg, `assert_environment()` con fallo duro sobre ambos.
   6. **Overlays de ground-truth solo en figuras de scoring post-congelamiento; nunca en
      figuras de iteración en dev** — mirar la verdad oculta mientras se itera el observable
      es tuning visual (acta 001, falsificador).

## 5. Qué NO es este programa

- No es un reboot del norte abandonado (reconstrucción de horizonte order-only,
  `nachocausal/docs/manuscript_limits_draft.md` §7.2/§7.4).
- No re-intenta los localizadores C1–C6/Page-Shoom en el canal nuevo sin pasar antes por M2 y
  la compuerta M3.
- No reabre `Q_trap` v2 (quedó `UNADJUDICATED_AT_CLOSURE` en nachocausal; sería otro contrato).
- Aunque M1 tenga éxito, el claim es *escala absoluta dada ρ desde la cardinalidad* — el
  eslogan "Order + Number = Geometry" formalizado en una familia — no localización de
  horizonte.

## 6. Estado de congelamiento y gobernanza (E5/E10)

| Objeto | Cuándo congela | Dónde |
|---|---|---|
| Este charter (canal, H1–H3 como preguntas, hitos+precedencia, reglas) | **HOY** (acta 001) | este fichero; sha256 en addendum del acta |
| Familia, regla de parche, carta, emparejamiento, enunciados exactos H1–H3 | acta M0 (comité, sesión propia) | futuro `docs/comite/comite_decision_00X_m0-family-freeze.md` |
| Umbrales, banda de semillas, contrato empírico | futuro pre-registro (solo si M3 = GO) | futuro `docs/preregistration_*.md` |

Herramientas de gobernanza, plazo vinculante: **antes del primer script comprometido** deben
existir `Makefile` (`verify-freeze`, `verify-figures`, `audit`, `verify-comite`; los targets
sobre conjuntos vacíos salen 0), `requirements.txt` pineado + lock, y las skills de
gobernanza invocadas en solo-lectura desde `~/nachocausal` @ `bcd4633` o portadas a commit
pineado. nachocausal permanece archivo de solo lectura.
