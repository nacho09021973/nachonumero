# M0 — dossier de trabajo (BORRADOR para el acta M0)

> **ESTADO: BORRADOR.** Materiales para el acta M0 (comité, sesión propia, según
> `docs/contrato_fundacional.md` §3/§6). Nada de lo aquí enunciado es un claim del repo hasta
> esa acta; los lemas requieren verificador independiente del autor (acta 001, falsificador).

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

## 5. Qué congela el acta M0 (lista cerrada)

1. Familia(s) y papeles (H1 vs H2), regla de parche, carta, emparejamiento.
2. Enunciados exactos de H1–H3 sobre esa familia (símbolos del charter: `D`, `𝒫`, `𝒬`, `M`).
3. Lemas §1–§3 con sus pruebas verificadas por mano independiente.
4. El norte del programa (o su rechazo/modificación).
5. Veredicto del terminal M0: `M0_CHANNEL_FORMALIZED` o `M0_FAMILY_NOT_SPECIFIABLE`.
