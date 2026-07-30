# M0 — dossier de trabajo (BORRADOR para la segunda sesión M0)

> **ESTADO: BORRADOR.** Materiales para el acta M0 (comité, sesión propia, según
> `docs/contrato_fundacional.md` §3/§6). Nada de lo aquí enunciado es un claim del repo hasta
> esa acta; los lemas requieren verificador independiente del autor (acta 001, falsificador).
>
> **Actualización 2026-07-30 — primera sesión M0 corrida y bloqueada.**
> `docs/comite/comite_decision_002_m0-family-and-north-adjudication.md` adjudicó este dossier
> y devolvió `RECOMMEND_REVISE_AND_RECONVENE` (custodio: `BLOCK`) — **no** se congeló ningún
> terminal. Motivos concretos: (1) bug de procedencia colgante en el commit sellado del
> artefacto M0 (corregido, ver `provenance/m0_two_family_test.json` regenerado); (2) hueco de
> herencia mayor que el de Remark A3 — el paquete `OP-1.1–1.3` (3+1D, adoptado por comité,
> auditado) nunca se citó (corregido, `docs/herencia_nachocausal.md` §2b); (3) tres objetos
> distintos llamados "caja de Kruskal fija" en la sesión — el comprometido `(T,X)` NO es
> convexo causalmente; el `(U,V)` recién definido SÍ lo es, y da un `TV` distinto (test del
> falsificador ejecutado, ver §4 abajo); (4) contradicción sin resolver dentro del propio
> `nachocausal` sellado (`manuscript:1178` vs `op12 §5`) — registrada, no arbitrada; (5) el
> norte llevaba lenguaje de novedad absoluta sin marcador de re-auditoría (corregido,
> `docs/norte_borrador.md`); (6) el charter no tiene terminal de congelamiento parcial — no se
> puede congelar "solo la parte probada" sin enmendar el contrato en la misma sesión que lo
> motiva. Este fichero recoge las correcciones documentales ya aplicadas; la **decisión de
> familia sigue sin tomarse** y se reserva a una segunda sesión M0 independiente.

## 1. Formalización del canal (enunciado exacto propuesto)

Con `D` parche de volumen finito, ρ constante conocida, `λ = ρ·Vol_g(D)`:

```text
P^{order+number}_{g,ρ}(A, n) = e^{−λ} λ^n / n! · P_{g,n}(A)          (factorización)
```

donde `P_{g,n}` es la ley fixed-n heredada (Lemma 2.1, nachocausal
`manuscript_limits_draft.md:273-277`). `N = |C|` es un invariante de orden: el canal no añade
σ-álgebra — es la ley **no condicionada**, y difiere de `fixed_n` por condicionamiento.

## 2. Lema de mezcla (identidad H2) — pendiente de verificación independiente

Para parejas con media igual (`λ = λ′ = μ`):

```text
TV(𝒫, 𝒬) = Σ_n Poi(μ; n) · TV(𝒫_n, 𝒬_n)
⇒ TV conjunta = 0 ⟺ Vol iguales Y 𝒫_n = 𝒬_n para TODO n ≥ 0
```

Sin término de interacción orden×número. Origen: acta 001 (matemático); estatus:
**EXPECTED con esbozo anclado, no adjudicado** — la prueba en M0 la verifica otra mano.

## 3. Lema de no-mezcla (corregido, acta 001 lógico)

El canal `fixed_n` se recupera por **condicionamiento** en `N = n` (no por proyección, que da
la mezcla). Implicación unidireccional: TV conjunta = 0 ⇒ TV fixed-n = 0 para todo n del
soporte; el recíproco es falso en general (ese es todo el contenido del canal).

## 4. Dossier de familia — la decisión del acta

Resultados del primer artefacto comprometido (`scripts/m0_two_family_test.py`, determinista,
sin semillas; serie en `figures/m0_two_family_test_series.csv`, figura
`figures/m0_two_family_test.png`, procedencia en `provenance/m0_two_family_test.json`;
regeneración byte-idéntica verificada con `make verify-figures`):

| Familia (ρ = 10, M = 1.0 vs 1.5) | Vol(M_A) | Vol(M_B) | cota TV |
|---|---|---|---|
| Rectángulo EF fijo (Prop 3.4) | 2.000000000000 | 2.000000000000 | **0.000000000000** |
| Caja de Kruskal fija (Prop 3.3; Vol = 16M²·I_box, I_box = 0.1345338049260) | 2.152540878816 | 4.843216977336 | **0.932164939320** |

La misma H1 produce terminales opuestos según la familia — la elección es adjudicación, no
implementación.

**Propuesta a adjudicar (no decidida):** congelar **ambas** familias con papeles distintos:

- **caja/diamante de Kruskal fijo** como familia canónica de **H1/M1** (N porta 16M²; el
  terminal esperado es `M1_POISSON_SEPARATION_PROVED`, pre-conocido módulo prueba — sin
  lenguaje de descubrimiento, Remark A3);
- **rectángulo EF fijo** como familia canónica de **H2/M2** (volumen igualado por
  construcción: es exactamente la clase residual donde se pregunta qué ve el orden para todo
  n; advertencia heredada: QMD falla ahí y solo se conoce un suelo de dos puntos ~1/n con
  alcanzabilidad abierta, `manuscript_limits_draft.md:517-523`).

**Checks abiertos para el acta:** (i) convexidad causal del parche elegido — requerida por
Lemma 2.1 y por el corolario H3; si la caja coordenada de Kruskal no es causalmente convexa,
sustituir por el **diamante causal de esquinas fijas en Kruskal**, que hereda la misma
factorización 16M²; (ii) nombrar la carta EF exacta (v de EF-ingoing vs t* — Eichhorn :135-140);
(iii) emparejamiento explícito de H1 (parche fijo, dos masas); (iv) auditoría de prioridad:
Remark A3, Teorema 3.9 y **Braun arXiv:2507.01907** (¿produce ya la versión finita con
tasa?, ver `docs/norte_borrador.md`); (v) adjudicación del norte (`docs/norte_borrador.md`).

### 4b. Resultado 3+1D preexistente (hallazgo acta 002) — no decide la familia por sí solo

`nachocausal/research_program/synthesis/op12_tv_zero_3p1.md` §3/§5 ya prueba, en 3+1D, sobre
una caja nula de Kruskal adimensional × S² completa **co-escalada con la masa**: leyes
fixed-n idénticas para todo n (§3) y `TV(order+number)=0 ⟺ M=M'` exacto (§5,
`N~Poisson(ρM⁴μ₁)`). Ver `docs/herencia_nachocausal.md` §2b para la cita completa, su cadena
de gobernanza, y la contradicción sin resolver con `manuscript:1178`. Diagnóstico de la
sesión (matemático + físico, acta 002, independientes): esta construcción **es** la
Proposición 3.3 (1+1D) "disfrazada" en 3+1D — la propia anotación de Prop 3.3 en
`manuscript_limits_draft.md:515` ya lo dice ("the construction is Theorem 3.1 in disguise").
En esta familia el orden causal no aporta nada (leyes idénticas para todo n); toda la
separación de H1 la porta `N` en solitario. **No decide qué familia se congela para H1**:
solo añade una tercera opción probada, cualitativamente idéntica en carácter a la caja de
Kruskal 1+1D ya comprometida — el problema de cuál (si alguna) es *la* familia sigue abierto.

### 4c. Desambiguación "caja de Kruskal": tres objetos, un test (acta 002, ejecutado)

El propio dossier llamaba "caja de Kruskal fija" a tres objetos distintos. Test mínimo del
falsificador ejecutado esta sesión (`scripts/m0_kruskal_uv_disambiguation.py`, determinista,
sin semillas; figura `figures/m0_kruskal_uv_disambiguation.png`, serie
`figures/m0_kruskal_uv_disambiguation_series.csv`):

| Objeto | Coordenadas | Convexo causalmente | `TV` (ρ=10, M=1.0 vs 1.5) |
|---|---|---|---|
| (i) Caja **comprometida** en `scripts/m0_two_family_test.py` | `(T,X)` fijo, numérico | **NO** (cara `X=const` es tipo-tiempo) | `0.932164939320` (sellado) |
| (ii) Órbita co-escalada de op12 §3/§5 | `(U,V)` nulo, adimensional, `φ_a=id` | Sí, pero es la Prop. 3.3/Thm 3.1 "disfrazada" — orden estéril | exacto, ver §4b |
| (iii) Caja fija **nueva** definida esta sesión | `(U,V)` nulo, numérico fijo | **SÍ** (demostrado, argumento de monotonía en 3 líneas — dos roles independientes) | `0.940214600757` |

Diferencia `|TV_i − TV_iii| = 0.008049661437` — dos regiones genuinamente distintas.
Finitud verificada explícitamente cerca de `U→0` y `V→0` (el lugar de bifurcación/horizonte):
`e^{-w}/w → 0.367879` (= `1/e`, finito) en ambos límites, en la cuadrícula completa y en
cheques puntuales. **Ningún objeto de esta tabla está todavía adjudicado como la familia de
H1/H3** — el test da un número a la ambigüedad de carta, no la resuelve.

### 4c-bis. Lectura de robustez del test de desambiguación (revisión del PI, 2026-07-30)

El PI revisó la figura de §4c y añadió una lectura que la sesión no había hecho explícita,
y que se registra aquí porque cambia el peso metodológico del test, no solo su presentación:

> **La gran separación no era un artefacto de que la primera caja no fuese causalmente
> convexa.** Al sustituir `(T,X)` por `(U,V)` (sí convexa), la TV de la cardinalidad sigue
> siendo enorme: `0.932 → 0.940`. La diferencia (`0.008`) carece de importancia física; lo
> importante es que ambas construcciones producen prácticamente el mismo fenómeno.

Consecuencias, tal como las planteó el PI:

- **El test mínimo del falsificador queda superado, no refutado.** Corregir la convexidad
  causal no elimina la separación — el defecto geométrico de `(T,X)` no era la causa de la
  cota alta de TV.
- **Tampoco aparece señal *order-only* en ninguno de los dos paneles.** Ambos muestran
  exclusivamente `P(N=n)`; el eje y de la figura ahora lo rotula explícitamente
  ("marginal de cardinalidad únicamente") para que esto no pueda pasar inadvertido.
- **La masa se identifica contando elementos porque la región observada tiene distinto
  volumen efectivo para cada `M`** — la misma lectura "la regla está fabricada con la
  cantidad que mide" que ya dio el físico en acta 002 §4 para el objeto (ii); ahora está
  confirmada también para el objeto (iii), recién definido y causalmente convexo.
- **El resultado sigue dependiendo del protocolo de selección de la región y de conocer o
  fijar `ρ`.** Esto es exactamente la disciplina que el charter ya exige (`RHO_STATUS =
  KNOWN_FIXED_CONSTANT`, §1) y la vulnerabilidad que identificó el físico bajo
  `ρ ↦ s^{−d}ρ` (acta 002 §4) — el PI lo reformula como propiedad general del diseño de
  ventana observacional, no solo como contraejemplo a una fórmula.

> **Conclusión del PI:** la objeción de no convexidad causal no salva ni destruye el
> ejemplo — el efecto de cardinalidad persiste bajo la reparación correcta. Esto **sí**
> constituye un control de robustez útil del resultado negativo (no proporciona
> reconstrucción causal ni información puramente ordinal), y demuestra que el problema de
> fondo es el diseño de la ventana observacional, no el defecto particular de la caja
> `(T,X)` vieja.

**Correcciones gráficas aplicadas** (ambas eran defectos reales, no de estilo — verificadas
antes de corregir): (1) el rótulo de TV en ambas figuras (`scripts/m0_two_family_test.py` y
`scripts/m0_kruskal_uv_disambiguation.py`) ahora lee explícitamente
`TV(ℒ(N|M=M_A), ℒ(N|M=M_B))`, para que nadie lo confunda con la TV del poset conjunto; (2)
el eje `N` de `m0_kruskal_uv_disambiguation.py` se amplió de 45 a 100 — con `N_MAX=45` las
curvas de `M=1.5` (pico en `λ≈48–51`) estaban cortadas antes de su máximo, ocultando la
forma completa de la distribución. Los números (`I_box`, `TV_lower`) no cambiaron; solo la
presentación. Regenerado y verificado byte-consistente con `make verify-figures`.

**Sobre la propuesta de reetiquetar `ILLUSTRATION_NOT_EVIDENCE` → `EXACT_DIAGNOSTIC —
CARDINALITY CHANNEL ONLY`:** el PI propuso este cambio de etiqueta si "la convexidad y los
volúmenes están demostrados y la TV se calculó sobre todo el soporte" — condiciones que de
hecho se cumplen aquí (convexidad demostrada §4c; volúmenes exactos por cuadratura
determinista; TV calculada sobre el soporte completo tras la corrección del eje). **No se
aplica unilateralmente en esta sesión.** Razón: la regla 6.ii del charter congelado
(`contrato_fundacional.md:106-108`) es un mandato general, sin excepciones, de que *toda*
figura M0–M2 lleve la etiqueta `ILLUSTRATION_NOT_EVIDENCE` antes de la compuerta M3 —
precisamente para que ninguna figura, por limpia que se vea, empiece a tratarse como
evidencia antes de tiempo. Cambiar la etiqueta de una figura concreta es una decisión de
gobernanza, no de presentación, y esta casa no las toma fuera de acta. Queda registrada
como propuesta concreta para la segunda sesión M0: o bien se resuelve como enmienda puntual
al charter (una sub-etiqueta dentro de la categoría "ilustración" para diagnósticos con
precondiciones demostradas), o se mantiene `ILLUSTRATION_NOT_EVIDENCE` como blanket rule y
esta lectura de robustez queda documentada en prosa (como aquí) en vez de en el rótulo de la
figura. Cualquiera de las dos es defendible; la elección no es del chair.

### 4c-ter. `Q_{M,F}`: el protocolo decide tanto como la hipótesis física (revisión del PI, 2026-07-30)

Segunda lectura del PI, esta vez sobre la figura original de §4 (`m0_two_family_test.png`),
que precisa y refuerza por qué el propio charter (`contrato_fundacional.md` §3/M0) exige
congelar la familia antes de tocar H1:

> En el panel izquierdo, ambas masas producen `N ~ Pois(20)` — la cardinalidad no contiene
> información sobre `M`. En el derecho, al fijar una caja cuyo volumen escala como `M²`,
> `λ(1.5) ≈ 2.25·λ(1)`, y la masa se distingue casi trivialmente contando elementos. No hace
> falta ninguna relación de orden: es una señal de volumen introducida por la elección de la
> familia, suponiendo conocida `ρ`. Por eso congelar la familia en M0 está plenamente
> justificado. La ley observada realmente es `Q_{M,F}`, donde `F` especifica la región y el
> protocolo; `H1: M=1` frente a `M=1.5` no define por sí sola el experimento. Si `F` se elige
> después de ver los resultados, puede fabricarse un terminal favorable o desfavorable.

Esta es, por un camino estadístico independiente, la misma conclusión de disciplina que ya
forzó el `BLOCK` de acta 002 (`NO_POST_HOC_TUNING`: "family selection by which terminal it
produces" — falsificador, acta 002 §5) — el PI la deriva aquí de la propia figura, no de la
disciplina procesal, lo que la hace una segunda confirmación independiente.

**Cautela añadida, matemáticamente exacta (desigualdad de procesamiento de datos para TV):**
`N` es función medible de la observación completa, así que `TV(canal completo) ≥ TV(N)`
**siempre** — pero esta desigualdad es informativa en una dirección y vacía en la otra:

- **Panel derecho:** `TV(N) ≥ 0.932` (cota de Bhattacharyya) `⇒ TV(order+number) ≥ 0.932`
  **también** — la cota se transmite al canal completo. Esto sí es una conclusión sobre H1.
- **Panel izquierdo:** `TV(N) = 0` exacto `⇒ TV(order+number) ≥ 0`, la desigualdad trivial —
  **no permite concluir nada** sobre el canal completo. El orden **podría todavía** separar
  las masas en esa misma familia: Prop. 3.4 (`manuscript_limits_draft.md:517-523`) no prueba
  ceguera de orden en el rectángulo EF fijo, solo dice que falla la diferenciabilidad en
  media cuadrática y que existe un suelo débil de dos puntos `~1/n` cuya alcanzabilidad por
  el canal de poset **sigue abierta**. Confundir "la marginal de N no ve nada" con "el canal
  completo no ve nada" sería precisamente el tipo de sobre-reclamación que `NO_RECONSTRUCTION_CLAIM`
  y la regla 5 (sin lenguaje de novedad antes de auditar) existen para prevenir.

**Rótulos corregidos en consecuencia** (`scripts/m0_two_family_test.py`, regenerado,
`figures/m0_two_family_test_series.csv` sha256 sin cambio —
`2ec3075cbc2e301e680a34205889a17b6d36f7c5f9d822f49051bdb49d6f4300`, confirmando que solo
cambió la presentación): panel izquierdo ahora lee explícitamente "sin conclusión sobre el
canal completo"; panel derecho hace explícita la transitividad
`TV(N) ≥ 0.932 ⇒ TV(order+number) ≥ 0.932`; el pie de figura nombra la desigualdad de
procesamiento de datos y cita Prop. 3.4 para la alcanzabilidad abierta del orden.

**Sobre la etiqueta `ILLUSTRATION_NOT_EVIDENCE` de esta figura (distinto de la propuesta de
§4c-bis para la figura de desambiguación):** el PI la considera **correctamente puesta aquí**
— "como resultado físico positivo, la figura no demuestra gran cosa; el panel derecho es
esencialmente un contador de volumen. Como diagnóstico metodológico, sí es muy valiosa."
No hay propuesta de cambio de etiqueta para este artefacto; queda `ILLUSTRATION_NOT_EVIDENCE`
sin discusión pendiente.

### 4d. F_B — familia candidata para H2/posición, propuesta pero NO definida por acta

Dos roles de la sesión M0 (matemático, físico) propusieron **independientemente** una familia
nueva no co-escalada — un "diamante causal 3+1D de esquinas fijas en datos dimensionales, con
simetría esférica completa" — como el objeto genuino para H2 y para el parámetro de posición
del norte. El falsificador de la propia acta 002 objetó: definir una familia nueva **en la
misma sesión** que adjudica el acta repite el patrón que el falsificador del acta 001 ya
condenó una vez (inventar y congelar sin revisión ciega independiente). **Disposición: F_B
queda registrada aquí como candidata nombrada, con lemas explícitamente abiertos — no se
congela, no se le asigna estatus de familia hasta que una sesión M0 posterior la revise.**

### 4e. Tabla de traducción de símbolos (para cuando se cite op11/op12 verbatim)

Colisiones confirmadas (acta 002, lógico + falsificador) entre el charter congelado y la
maquinaria heredada de `op11`/`op12`. Ninguna cita textual de esos ficheros debe entrar en
prosa de `nachonumero` sin pasar por esta tabla:

| Símbolo | En el charter (`contrato_fundacional.md`) | En `op11`/`op12` | Resolución propuesta (no decidida) |
|---|---|---|---|
| `λ` | Media de Poisson, `λ = ρ·Vol_g(D)` | Vector de forma de parche `(v0,v1,u_out,u_in,ε_s)` | Renombrar el vector de forma `σ_shape` o `Λ_shape`; `λ` queda reservado a la media |
| `D` | Parche | Mapa de dualidad BH/WH (`D²=id`) | Renombrar el mapa de dualidad `𝔡` o `Dual` |
| `M` | Masa (uso único de esa letra) | `(M,g)` = variedad completa en Thm 3.2 | Introducir letra nueva para la variedad (p. ej. `𝓜`) al re-derivar H3 |

Adicionalmente: `prec` en `op11:79-86` es causalidad **ambiente** (no intrínseca al parche) —
el charter y este dossier nunca declaran cuál usan; debe fijarse explícitamente antes de citar
Lemma 2.1/§2 de op12, o se corre el riesgo de mezclar dos experimentos distintos
(`FAILED_DATA_CONTRACT` en la terminología de op11).

## 5. Qué congela el acta M0 (lista cerrada)

1. Familia(s) y papeles (H1 vs H2), regla de parche, carta, emparejamiento.
2. Enunciados exactos de H1–H3 sobre esa familia (símbolos del charter: `D`, `𝒫`, `𝒬`, `M`).
3. Lemas §1–§3 con sus pruebas verificadas por mano independiente.
4. El norte del programa (o su rechazo/modificación).
5. Veredicto del terminal M0: `M0_CHANNEL_FORMALIZED` o `M0_FAMILY_NOT_SPECIFIABLE`.
