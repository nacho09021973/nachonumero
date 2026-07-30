# Corolario terminal — reducción exacta de la TV a la cardinalidad

> **ESTADO:** `PROVED_AS_DIRECT_COROLLARY / SCOPED / NO_NOVELTY_CLAIM`  
> **CANAL:** `order+number` con `RHO_STATUS = KNOWN_FIXED_CONSTANT`  
> **FECHA:** 2026-07-30

## 1. Pregunta que se cierra

En una familia donde las leyes del poset condicionado a `N=n` coinciden para
todas las masas, ¿añade el orden información para distinguir la masa después de
observar `N`, o toda la separación del canal conjunto procede de la
cardinalidad?

La respuesta es exacta:

\[
\boxed{
\operatorname{TV}(Q_M,Q_{M'})
=
\operatorname{TV}\!\left(
\operatorname{Poi}(\lambda_M),
\operatorname{Poi}(\lambda_{M'})
\right)
}
\]

El orden condicionado a `N` no añade información sobre la masa dentro de esa
familia.

## 2. Hipótesis y alcance

Sea

\[
\Omega=\bigsqcup_{n\ge 0}\Omega_n
\]

el espacio de posets finitos no etiquetados, separado por cardinalidad. Supóngase
que, para todo `n≥0`,

\[
P_{M,n}=P_{M',n}=:R_n.
\]

En la familia Schwarzschild 3+1D coescalada, con sector temporal y forma
adimensional del parche fijos, esta hipótesis ya está demostrada en
`nachocausal/research_program/synthesis/op12_tv_zero_3p1.md` §3. Allí

\[
\lambda_M
=
\rho\,M^4\,\mu_1(K_{1,\mathrm{shape}}).
\]

El presente documento no congela una familia M0: las actas 002 y 003 dejaron
expresamente la familia sin adjudicar y `M0_TERMINAL=NONE`. Solo registra una
consecuencia exacta de la subfamilia ya probada.

## 3. Prueba

La ley conjunta se factoriza, para \([P]\in\Omega_n\), como

\[
Q_M([P],n)
=
\operatorname{Poi}(\lambda_M;n)\,R_n([P]).
\]

Por tanto,

\[
\begin{aligned}
2\,\operatorname{TV}(Q_M,Q_{M'})
&=
\sum_{n\ge0}\sum_{[P]\in\Omega_n}
\left|
\operatorname{Poi}(\lambda_M;n)R_n([P])
-
\operatorname{Poi}(\lambda_{M'};n)R_n([P])
\right|\\
&=
\sum_{n\ge0}
\left|
\operatorname{Poi}(\lambda_M;n)
-
\operatorname{Poi}(\lambda_{M'};n)
\right|
\sum_{[P]\in\Omega_n}R_n([P])\\
&=
\sum_{n\ge0}
\left|
\operatorname{Poi}(\lambda_M;n)
-
\operatorname{Poi}(\lambda_{M'};n)
\right|.
\end{aligned}
\]

La última expresión es dos veces la TV entre las marginales Poisson. Queda
probada la igualdad. ∎

## 4. Especialización a los diagnósticos Kruskal de M0

La Proposición 3.3 de
`nachocausal/docs/manuscript_limits_draft.md` prueba en 1+1D que, sobre una caja
fija de coordenadas de Kruskal, la medida normalizada, la cópula y la ley del
poset a cada `n` son independientes de la masa. Por el mismo argumento anterior,
para los dos protocolos Kruskal ya calculados en M0:

\[
\operatorname{TV}(\texttt{order+number})
=
\operatorname{TV}(N).
\]

Con los valores actualmente registrados por los scripts corregidos:

- caja fija `(T,X)`: `TV(order+number) = 0.979891673469`;
- caja fija `(U,V)`: `TV(order+number) = 0.982684684763`.

Estas igualdades no convierten ninguna de las dos cajas en la familia oficial de
M0 y no resuelven sus diferencias geométricas. Solo corrigen la interpretación:
en esos dos diagnósticos Kruskal, toda la separación entre masas procede
exactamente de `N`.

La reducción no se aplica al rectángulo EF del panel izquierdo. Allí
`TV(N)=0`, pero la ley fixed-n puede depender de la masa; por tanto, el canal
completo podría todavía separar.

## 5. Lectura terminal

Este corolario cierra por completo la pregunta pequeña, pero no constituye un
programa nuevo:

- no identifica conjuntamente masa y posición;
- no trata familias de parches no coescaladas;
- no reconstruye ni localiza el horizonte;
- no aporta una novedad independiente: la factorización Poisson y la igualdad
  de las leyes fixed-n ya estaban en los documentos heredados;
- no autoriza M1, M2, M3, simulaciones ni una nueva sesión M0.

Su valor es únicamente dejar una conclusión exacta y bien tipada: **en la
subfamilia indicada, `N` contiene toda la información discriminante sobre la
masa disponible en el canal `order+number`.**
