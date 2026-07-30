# Nota de cierre de `nachonumero`

> **DECISIÓN DEL PI:** abandonar el programa en M0  
> **FECHA:** 2026-07-30  
> **ESTADO:** `PROGRAM_ABANDONED_AT_M0`  
> **TERMINAL CIENTÍFICO M0:** `NONE`

## 1. Decisión

`nachonumero` se abandona en M0. No se celebrará otra sesión M0 y no se abrirán
M1, M2 ni M3.

La razón decisiva es una estimación subjetiva de aproximadamente un **99 % de
probabilidad de fracaso**, entendiendo por fracaso no publicar cualquier nota
técnica, sino no alcanzar el éxito central que justificaba el programa:

> un resultado original, físicamente defendible y publicable sobre la
> identificabilidad conjunta de masa y posición en Schwarzschild 3+1D, con tasa
> finita, a partir del canal `order+number` con densidad conocida y una regla de
> parche fijada sin oportunismo.

El 99 % no es una frecuencia medida, una salida de simulación, un intervalo de
confianza ni una probabilidad matemática demostrada. Es una **estimación
decisoria del PI** a la vista del estado actual y sirve para justificar que no
se inviertan más meses en una línea con una expectativa de éxito residual del
orden del 1 %.

## 2. Evidencia que sustenta el cierre

1. **La parte sencilla ya estaba esencialmente resuelta.** La subfamilia
   coescalada 3+1D de `nachocausal` ya demuestra igualdad de las leyes fixed-n
   para toda masa y separación `order+number` por la media Poisson. El
   corolario terminal de este repositorio precisa que, allí, la TV conjunta es
   exactamente la TV de `N`. Es una conclusión correcta, pero no una novedad
   suficiente para sostener el nuevo programa.

2. **La pregunta residual no es pequeña.** Lo pendiente exige una familia 3+1D
   no coescalada y físicamente defendible, una noción precisa de posición
   módulo la simetría de Killing, identificabilidad conjunta y una tasa finita.
   Nada de eso quedó congelado ni probado.

3. **M0 no convergió.** Las actas 002 y 003 terminaron en
   `RECOMMEND_REVISE_AND_RECONVENE`; la segunda añadió `AUDIT_FAIL`, `BLOCK` y
   `M0_TERMINAL=NONE`. Dos rondas no consiguieron fijar conjuntamente familia,
   parche, carta, H1–H3 y norte.

4. **El protocolo puede decidir el resultado.** Para la misma comparación de
   masas, una ventana produce `TV(N)=0` y otra una TV próxima a uno. Esta
   dependencia no invalida el canal `order+number`, pero muestra que una
   separación alta puede obtenerse eligiendo la ventana sin resolver la
   pregunta general. La ley relevante es `Q_{M,F}`, no una ley de la masa
   aislada del protocolo `F`.

5. **Continuar favorecería la migración del objetivo.** Tras cerrar la parte
   elemental, el único camino restante consiste en diseñar nuevas familias,
   nuevos lemas y nueva infraestructura. Eso repetiría el patrón que se quería
   evitar: una prueba inicial favorable seguida de una ampliación prolongada
   del alcance y una rebaja posterior del significado físico.

## 3. Qué queda registrado

- El canal `order+number` es legítimo y físicamente distinto del canal fixed-n.
- La cardinalidad puede separar masas cuando `ρ` es conocida y el volumen del
  parche depende de la masa.
- En la subfamilia Kruskal coescalada demostrada, la TV del canal completo
  coincide exactamente con la TV de la cardinalidad.
- La elección de la familia observacional es parte del experimento y debe
  fijarse antes de interpretar una separación.
- Los diagnósticos deterministas y las actas M0 se conservan como registro del
  camino seguido.

## 4. Qué no se afirma

Este cierre no afirma que:

- la teoría de conjuntos causales sea falsa;
- `order+number` sea inútil o matemáticamente imposible;
- los resultados ya probados sean incorrectos;
- exista un teorema que asigne exactamente un 99 % de fracaso;
- nadie pueda resolver en el futuro la pregunta residual.

Afirma algo más limitado: **con la evidencia y el alcance actuales, no es
razonable que este repositorio continúe persiguiendo esa pregunta.**

## 5. Disposición final

A partir de esta nota:

- no se diseñan nuevas familias de parches;
- no se convoca otra sesión M0;
- no se ejecutan simulaciones, semillas ni validaciones;
- no se intentan M1, M2 o M3;
- no se amplía el norte para rescatar el programa;
- el repositorio se conserva como registro histórico en estado de solo lectura.

El corolario exacto sobre la reducción de TV a `N` es el último resultado
técnico incorporado. Se registra como consecuencia acotada y sin lenguaje de
novedad. No abre una continuación.
