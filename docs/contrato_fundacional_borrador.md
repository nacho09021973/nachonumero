# Contrato fundacional — BORRADOR

> **ESTADO: BORRADOR / NO CONGELADO / SIN ADJUDICAR.**
> Requiere adjudicación de comité (/comite) en sesión independiente antes de
> congelarse. Ninguna semilla quemada; ningún dato de validación visto; ningún
> umbral sellado. Fecha del borrador: 2026-07-30.

## 0. Pregunta central

> Con densidad de sprinkling ρ **conocida**, ¿qué información sobre la
> geometría de Schwarzschild — empezando por la masa absoluta M — es
> identificable a partir de la ley conjunta del orden causal no etiquetado y la
> cardinalidad N de un parche, que no lo era en el canal fixed-n order-only?

Formalmente: caracterizar separación e igualdad de leyes para
`P^{order+number}_{g,ρ}` (notación heredada de
`nachocausal/docs/manuscript_limits_draft.md`), donde la observación de un
parche P sprinkleado en (M, g) es el par `(orden no etiquetado, N)` y
`N ~ Poisson(ρ·Vol_g(P))`.

## 1. Declaración de canal (regla de higiene)

```text
CHANNEL = order+number
RHO_STATUS = KNOWN (parte del modelo)
```

Todo enunciado, script y claim de este repo declara su canal. Un resultado del
canal `fixed_n` (p. ej. Teorema 3.1 heredado) nunca se cita como si valiera
aquí, ni al revés. Mezclar canales es un error de contrato, no un matiz.

## 2. Hipótesis de trabajo iniciales

- **H1 (separación por media de Poisson — candidato a primer teorema).**
  Sobre la órbita de dilatación del Teorema 3.1 con ρ fija y conocida, los
  volúmenes de parche difieren cuando M difiere; por tanto las marginales de N
  son Poisson de medias distintas y `TV(P,Q) > 0`, con cota inferior explícita
  vía el testigo `f = N` y el certificado OP-1.3
  (`TV_lower_f = max(0, |μ_P − μ_Q| − radius_P − radius_Q)`).
  Esperado: cierto y cuantificable. Su valor no es la sorpresa sino fijar la
  base: qué separa N **solo**.
- **H2 (clases residuales con volumen igualado — la pregunta real).**
  Restringido a parejas (g, g′) y parches con `Vol_g(P) = Vol_{g′}(P′)` (media
  de Poisson idéntica), ¿persiste la ceguera fixed-n o la interacción
  orden×número separa leyes que ningún factor separa por sí solo?
  Resultado abierto en ambas direcciones; ambas son publicables.
- **H3 (límites que N no levanta).** El Teorema 3.2 (horizonte global no es
  funcional de un parche finito) es independiente del canal: conocer N no
  convierte un parche finito en el futuro completo. Enunciar y probar la
  versión order+number como límite permanente del programa.

## 3. Hitos y terminales tipados

### M0 — Formalización del canal

Definir `P^{order+number}_{g,ρ}`, la familia de geometrías/parches admitida, y
el lema de no-mezcla (proyección a orden recupera el canal fixed-n
condicionado). Sin simulaciones.

```text
M0_CHANNEL_FORMALIZED | M0_FAMILY_NOT_SPECIFIABLE
```

### M1 — Qué separa N solo (H1)

Teorema de separación sobre la órbita de dilatación con cota TV explícita.
Análisis determinista; sin datos de validación.

```text
M1_POISSON_SEPARATION_PROVED | M1_SEPARATION_DEGENERATE | M1_OPEN_BLOCKED
```

### M2 — Clases residuales de volumen igualado (H2)

Caracterizar (o acotar a la subfamilia candidata, al estilo
`TV_ZERO_CLASS_SCOPED_TO_CANDIDATE_FAMILY` de OP-1.2) qué añade el par
orden×número más allá de la escala.

```text
M2_RESIDUAL_CLASS_CHARACTERIZED | M2_SCOPED_TO_CANDIDATE_FAMILY |
M2_BLINDNESS_PERSISTS | M2_CHARACTERIZATION_OPEN
```

### M3 — Compuerta (GO/NO-GO empírico y dimensional)

Solo con M1 y M2 resueltos: decidir por comité si un benchmark de
recuperabilidad en el canal nuevo está justificado, en qué dimensión
(1+1 solo si demostrablemente instrumental — lección WP5), y con qué
pre-registro. Hasta esa compuerta, **este repo no ejecuta validaciones**.

```text
M3_GO_BENCHMARK | M3_NO_GO_THEORY_ONLY | M3_BLOCKED
```

## 4. Reglas selladas de método (heredadas, en vigor desde ya)

1. El embedding oculto solo puntúa; nunca define ni guía observables.
2. `dev/` (exploración) y validación estrictamente separados; umbrales
   congelados antes de ver datos de validación.
3. Semillas: banda virgen propia, declarada en el congelamiento del futuro
   pre-registro, disjunta de la banda reservada de nachocausal.
4. Toda cifra publicada es salida literal de un script determinista comprometido.
5. Prioridad bibliográfica: se audita por teorema; sin lenguaje de novedad
   absoluta antes de auditoría.
6. **Visualización obligatoria (impuesta por el PI, 2026-07-30, no sujeta a
   voto del comité):** todo resultado — ilustración de prueba, exploración
   numérica o validación post-compuerta — se entrega con su gráfica
   comprometida en el repo, generada por el mismo script determinista que
   produce los números. Un resultado sin figura no es reportable. Racional:
   los números pueden decir lo que quieran; en una representación gráfica se
   ve exactamente si hay algo o si no tiene sentido (lección terminal de
   nachocausal, donde el vacío del programa solo se hizo visible al graficar).

## 5. Qué NO es este programa

- No es un reboot del norte abandonado (reconstrucción de horizonte order-only,
  `nachocausal/docs/manuscript_limits_draft.md` §7.2/§7.4).
- No re-intenta los localizadores C1–C6/Page-Shoom en el canal nuevo sin pasar
  antes por M2 y la compuerta M3.
- No reabre `Q_trap` v2 (quedó `UNADJUDICATED_AT_CLOSURE` en nachocausal; sería
  otro contrato).

## 6. Congelamiento

Este borrador se congela solo tras un acta de /comite favorable en sesión
independiente. El acto de congelar fija: familia de geometrías, enunciados
exactos de H1–H3, terminales, y (si M3 llega a GO) el pre-registro con su banda
de semillas y sello de umbrales.
