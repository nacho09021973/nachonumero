# Candidato de congelación M0 — familia Schwarzschild 3+1 `order+number`

```text
STATUS: CANDIDATE / NOT FROZEN / FOR INDEPENDENT NEXT-SESSION REVIEW
M0_TERMINAL: NONE
CHANNEL: order+number
RHO_STATUS: KNOWN_FIXED_CONSTANT
```

Este documento ejecuta la corrección reversible de
`docs/comite/comite_decision_003_m0-second-session-reinspection.md` §9.5 fuera de la
sesión que habrá de adjudicarlo. No enmienda el charter, no congela una familia y no
autoriza M1. Una nueva sesión M0, con revisores que no hayan redactado estas correcciones,
debe aceptar, corregir o rechazar cada lema.

## 1. Objeto probabilístico e hipótesis

Se fija una constante común `ρ` con `0 < ρ < ∞`; `ρ` es conocida, queda fuera del espacio
de parámetros y no puede reajustarse entre dos hipótesis. Para cada parámetro `θ`, el
parche medible `D_θ` satisface

```text
0 < μ_θ(D_θ) = Vol_{g_θ}(D_θ) < ∞.
```

La medida positiva `μ_θ` es atomless y la relación causal ambiente restringida a
`D_θ × D_θ` es medible. Se observa el PPP de intensidad `ρ μ_θ` solamente mediante

```text
O_θ = ([Ord(C_θ)], N_θ),       N_θ = |C_θ|.
```

El espacio muestral es la unión disjunta numerable de clases de isomorfismo de posets
finitos, estratificada por `N=n`. Con
`Λ_θ = ρ μ_θ(D_θ)` y `P_{θ,n}` la ley `fixed_n`,

```text
P_θ(A,n) = exp(-Λ_θ) Λ_θ^n/n! · P_{θ,n}(A).
```

El caso `n=0` está incluido; su ley condicional es la masa unitaria en el poset vacío.

## 2. Espacio de parámetros y mapa de parche candidatos

Se hereda, sin editar, la geometría de
`nachocausal/research_program/synthesis/op11_spherical_dual_target.md`. Sean

```text
σ ∈ {+,-},                 0 < M_min ≤ M ≤ M_max < ∞,
q = (v0,v1,u_out,u_in,εs),
0 < v0 < v1,               u_out>0, u_in>0,
u_in v1 ≤ 1-εs,            0 < εs < 1.
```

En coordenadas de Kruskal adimensionales `(U,V,ω)`, `ω∈S²`, el mapa de parche es

```text
F(M,σ,q) = K^σ_{M,q},
K^+_{M,q} = {V∈[v0,v1], U∈[-u_out,u_in], ω∈S²},
K^-_{M,q} = Dual(K^+_{M,q}).
```

La desigualdad separa el borde interior de la singularidad `UV=1`. El modelo porta la
métrica Schwarzschild de masa `M`, orientación temporal de sector `σ`, medida positiva y
causalidad **ambiente** del Schwarzschild maximal restringida al parche. Usar causalidad
intrínseca definiría otro experimento.

El espacio candidato antes de cocientar es

```text
Θ_raw = [M_min,M_max] × {+,-} × Q_adm.
```

### Lema candidato de convexidad causal

En el sector BH cubierto por `K^+`, toda curva causal futura tiene `U` y `V` monótonas en
la orientación declarada. Si sus extremos pertenecen a los intervalos cerrados de la caja,
la monotonía impide que abandone esos intervalos y vuelva a entrar; como se incluye `S²`
completa, tampoco existe fuga angular. Por tanto la relación causal ambiente restringida
coincide allí con la relación intrínseca al parche. El parche dual hereda la afirmación
mediante la isometría con inversión temporal `Dual`.

Esta es una prueba candidata, no una cita literal de `op11`; la próxima sesión debe revisar
los signos globales de monotonía, los bordes nulos y la extensión a ambos sectores antes de
usar el lema.

## 3. Gauge de Killing y tipo físico de posición

Para `c>0`, la traslación de Killing actúa en la carta como

```text
B_c(U,V,ω) = (cU,c^{-1}V,ω),
B_c·q = (c^{-1}v0,c^{-1}v1,c u_out,c u_in,εs).
```

Conserva `UV`, `dU dV`, `r`, la métrica, la medida y la causalidad orientada dentro del
mismo sector. Dos vectores `q,q'` relacionados por esta acción representan el mismo
emplazamiento físico trasladado a lo largo de la órbita estacionaria. En consecuencia,
“posición” no se tipa como las cinco coordenadas crudas, sino como

```text
ξ = [q]_B ∈ Q_adm / {B_c : c>0}.
```

El espacio físico candidato es

```text
Θ_F = [M_min,M_max] × {+,-} × (Q_adm/B).
```

Las comparaciones deben usar clases `ξ`; escoger representantes distintos de la misma clase
no crea una alternativa estadística. La próxima sesión debe verificar que la acción preserva
todo `Q_adm` y decidir si el sector `σ` forma parte del target o se estudia en experimentos
separados.

## 4. H1 candidato — separación por escala a posición fija

Para un sector `σ` y una clase de posición `ξ` comunes, se comparan

```text
θ=(M,σ,ξ),       θ'=(M',σ,ξ),       M≠M'.
```

Se elige una vez un representante `q` de `ξ` y se usa la misma forma adimensional en ambos
miembros. Por la órbita de dilatación documentada en `op12`,

```text
μ_{M,σ,q}(K) = M^4 μ_{1,σ,q}(K),
P_{M,σ,q,n} = P_{M',σ,q,n}       para todo n≥0.
```

Así, las medias `Λ=ρM⁴μ_1(K)` y `Λ'=ρM'⁴μ_1(K)` son distintas. Siempre vale

```text
TV(P_θ,P_θ') ≥ TV(Poi_Λ,Poi_Λ')
             ≥ 1-exp[-(sqrt(Λ)-sqrt(Λ'))²/2].
```

En esta órbita concreta, la igualdad de todas las leyes condicionales hace que la primera
desigualdad sea igualdad con la TV Poisson exacta. La expresión de Bhattacharyya de la
segunda línea sigue siendo solo una cota inferior.

## 5. H2 candidato — fibra de volumen igual

La fibra de comparación residual es

```text
E_μ = {(θ,θ')∈Θ_F² :
       θ≠θ',  μ_θ(D_θ)=μ_{θ'}(D_{θ'})=μ,  0<μ<∞}.
```

Puede variar `M`, `ξ` o ambos; no puede variar `ρ`. Para cualquier pareja de `E_μ`,

```text
TV(P_θ,P_θ') =
  Σ_{n=0}^∞ Poi(ρμ;n) · TV(P_{θ,n},P_{θ',n}).
```

La prueba es estrato por estrato en la unión disjunta por cardinalidad: los pesos Poisson son
comunes y la variación total suma las variaciones de las medidas finitas de cada estrato.
Como `ρμ>0`, todos los pesos, incluido `n=0`, son positivos. En particular,

```text
TV(P_θ,P_θ')=0  ⇔  P_{θ,n}=P_{θ',n} para todo n≥0.
```

La identidad es un lema candidato completo. No se afirma que `E_μ` contenga ya una pareja
`TV=0`. Sí existe una pareja off-diagonal de volumen igual si el sector forma parte del
target: `op11` empareja `(M,+,q)` con su dual `(M,-,q)` mediante una isometría que preserva
la medida positiva e invierte la orientación temporal. Eso prueba no-vacuidad de `E_μ`, no
igualdad de las leyes de posets orientados: éstas se relacionan por dualización. Si la próxima
sesión separa los sectores en experimentos distintos, la **no-vacuidad off-diagonal
intrasector de `E_μ`** vuelve a ser una obligación explícita, no algo que pueda seleccionarse
después de observar un resultado.

## 6. H3 candidato — límite heredado de parche finito

El horizonte de eventos global no es funcional de los observables de un parche finito. El
canal presente solo añade la cardinalidad del mismo parche a su orden inducido, por lo que
el argumento del Teorema 3.2 heredado sigue aplicando. H3 se registra exclusivamente como
este corolario; no es un teorema nuevo, no identifica un horizonte global y no autoriza
scoring contra un embedding.

## 7. Norte candidato y techo de claim

Pregunta:

> ¿Qué clases `(M,ξ)` son identificables a partir de la ley completa de
> `([Ord(C)],N)` en la familia `Θ_F`, con `ρ` conocida?

La salida A sería un resultado finito de identificabilidad o tasa para `(M,ξ)` en 3+1D. La
salida B sería una clasificación de clases no identificables para el canal intrínseco
completo. `r=2M` puede aparecer solo como cantidad derivada dentro de Schwarzschild, nunca
como horizonte global reconstruido desde un parche. No se usará “primer resultado” ni otra
reclamación de prioridad antes de una auditoría por teorema.

Braun (CQG 43 045015, 2026) se usa con este techo exacto: espaciotiempos globalmente
hiperbólicos, volumen finito común y leyes de matrices cronológicas **indexadas** para todo
tamaño de muestra. No suministra aquí una tasa finita, un resultado minimax ni el target
paramétrico `(M,ξ)`; tampoco se promueve sin prueba al cociente de posets no etiquetados.

## 8. Predicado candidato del terminal negativo

La mera incompletitud documental no activa `M0_FAMILY_NOT_SPECIFIABLE`. El token solo puede
proponerse si una revisión independiente, sobre una especificación anterior a la sesión,
demuestra simultáneamente que no existe dentro del alcance del charter ningún espacio
admisible no vacío que permita:

1. una pareja H1 off-diagonal con `ρ` común y el emparejamiento fijado antes del cálculo; y
2. una fibra H2 off-diagonal de volumen igual, físicamente inequivalente tras todos los
   cocientes de gauge, sobre la que la identidad de mezcla esté bien tipada.

La demostración debe respetar las hipótesis de medida, causalidad y volumen de §1, y no puede
obtenerse eligiendo familia después de ver el terminal. Si falta una prueba, si la fibra aún
no se ha caracterizado o si existen candidatos pendientes como éste, el estado es
`REVISE/BLOCK`, no el terminal negativo.

## 9. Compuerta para la próxima sesión

Antes de emitir cualquier terminal M0, la sesión independiente debe:

1. verificar el cociente de boost y el lema de convexidad;
2. probar o refutar la no-vacuidad off-diagonal de `E_μ`;
3. verificar la identidad de mezcla y el tratamiento de `n=0`;
4. decidir el tratamiento de los sectores BH/WH;
5. auditar el alcance de Braun y cualquier lenguaje de prioridad;
6. hacer backward audit contra el charter congelado.

Hasta entonces:

```text
CANDIDATE_M0_STATUS=REVIEW_REQUIRED
M0_TERMINAL=NONE
M1_AUTHORISED=NO
```
