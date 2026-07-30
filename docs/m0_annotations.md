# Anotaciones M0 sobre etiquetas `[UNVERIFIED]` del charter congelado

> Este fichero **no modifica** `docs/contrato_fundacional.md` (congelado por acta 001; su
> sha256 sigue siendo el registrado en `docs/freeze_manifest.sha256` y en el addendum §12 de
> `docs/comite/comite_decision_001_...md`). Registra hallazgos de sesión que **resuelven**
> una etiqueta que el propio charter dejó explícitamente diferida — nunca reescribe prosa ya
> congelada. Cada entrada cita el hallazgo que la resuelve; la incorporación textual al
> charter (si procede) es competencia de una acta de congelamiento posterior, no de esta nota.

## A1 — `contrato_fundacional.md:159-161`, el peso `r²sinθ` en 3+1D

**Texto congelado (citado, no modificado):**

> "1+1D es *más* degenerado para order+number que para order-only (densidad de volumen
> coordenada exactamente uniforme, det g = −1); en 3+1 el peso r²sinθ rompe esa degeneración
> `[UNVERIFIED — derivación a redactar en M3]`."

**Hallazgo que resuelve la etiqueta (acta 002, `docs/comite/comite_decision_002_m0-family-and-north-adjudication.md`
§2, físico; verificado independientemente por el verificador bibliográfico y el
falsificador de la misma acta):**

La especulación del charter es **incorrecta en la dirección afirmada**. Cálculo directo: en
coordenadas de Eddington–Finkelstein entrantes, `ds² = -(1-2M/r)dv² + 2 dv dr + r² dΩ²`, el
bloque `(v,r)` tiene determinante `g_vv g_rr − g_vr² = -1`, **independiente de M** — exactamente
como en 1+1D (`nachocausal/docs/manuscript_limits_draft.md:214-228`, `det g = −1`). Lo mismo
vale en coordenadas de Schwarzschild `(t,r)`: `g_tt g_rr = −1`. Por tanto:

```text
√(−g₄) = r² sinθ,     SIN dependencia de M en ninguno de los dos casos.
```

El peso `r² sinθ` **no rompe** la degeneración: cambia la ley de *orden* dentro de la caja
(la densidad angular no es uniforme en ese sentido), pero el **volumen** de cualquier caja de
coordenadas `(v,r,θ,φ)` o `(t,r,θ,φ)` fija sigue siendo exactamente independiente de la masa
en 3+1D, tal como en 1+1D. Consecuencia: `N` es ciego a `M` para toda caja de coordenadas fija
EF/Schwarzschild, en toda dimensión — una conclusión **más fuerte y de signo opuesto** a la
que el charter especulaba, no una corrección menor.

**Verificación independiente cruzada (acta 002, verificador bibliográfico):** confirmado por
cómputo directo del bloque `(v,r)`. **Verificación independiente cruzada (acta 002,
falsificador):** consistente con el propio panel EF ya comprometido en
`scripts/m0_two_family_test.py` (`vol_ef` es idéntico para `M_A` y `M_B` por construcción,
`Vol(M=1.0)=Vol(M=1.5)=2.0` exacto), que ya exhibía esta independencia sin que se hubiera
señalado como generalización dimensional hasta ahora.

**Disposición:** la etiqueta `[UNVERIFIED — derivación a redactar en M3]` queda **resuelta**
por este hallazgo, con esta anotación como registro. La incorporación textual al cuerpo del
charter (reemplazar la frase especulativa) se hace, si se decide, en la **próxima acta de
congelamiento** (la segunda sesión M0 que pide `comite_decision_002` §9) — no aquí, y no como
edición silenciosa de prosa ya firmada por el PI.

**No usar todavía como base de ningún claim de M1/M2**: resuelve una etiqueta de contexto del
charter, no adjudica por sí sola qué familia se congela — eso sigue pendiente de la acta 002
§9 (ambigüedad de carta: tres objetos distintos llamados "caja de Kruskal" en la sesión;
convexidad causal no verificada para el objeto realmente comprometido).
