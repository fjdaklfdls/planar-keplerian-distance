# Sharpness of the twelve-critical-point bound for the planar Keplerian distance

**Jingrui Duan** · [Read the paper](Duan-Keplerian-distance.pdf) · [LaTeX source](main.tex) · [Check the arithmetic](check.py)

Two points move independently, one on each of two ellipses in the same plane. The ellipses share a focus. How many pairs of positions can make the squared distance stationary with respect to both motions?

[Gronchi, Baù and Grassi (2023, §7)](https://arxiv.org/pdf/2305.13900v1#page=20) proved an upper bound of twelve in the finite case. Their numerical experiments led them to conjecture that the maximum was ten. **The following example attains twelve**, settling the maximum in this setting.

## The example

Let $u$ and $v$ each range over one full turn. Both ellipses have a focus at the origin.

$$
P(u)=\left(\cos u-\frac{195}{197},\ \frac{28}{197}\sin u\right).
$$

$$
Q(v)=\frac{1}{29}
\begin{pmatrix}20&-21\\21&20\end{pmatrix}
\begin{pmatrix}\frac{41}{25}\cos v-\frac{164}{125}\\[3pt]\frac{123}{125}\sin v\end{pmatrix}.
$$

Write $D(u,v)=\|P(u)-Q(v)\|^2$. A critical pair satisfies both $D_u=0$ and $D_v=0$.

* At each of the two crossings, the points coincide and both derivatives vanish.
* At ten further pairs, the segment joining the points is perpendicular to both tangents. The proof counts these pairs by sign changes, so it needs no rounded coordinates.

The twelve pairs comprise three local minima, three local maxima and six saddles.

## Verify the result

| Reading goal | File |
| --- | --- |
| Start from the unit circle and work through the geometry | [Illustrated guide, 12 pages](from_circle_to_twelve_pairs.pdf) |
| Check the short sign argument by hand | [One-page calculation](two_slopes.pdf) |
| Use coordinates and differentiation | [Exact coordinate method, 3 pages](exact_twelve_pairs.pdf) |
| Check the classification and the proof of nondegeneracy | [Full manuscript, 7 pages](Duan-Keplerian-distance.pdf) |

The notes give alternative calculations for the same ellipses. Each PDF has accompanying LaTeX source. To reproduce the arithmetic in the **manuscript**, run the following command from the repository root with Python 3.8 or later. It uses only the standard library.

~~~sh
python check.py
~~~

The script checks the inequalities and sign counts. The paper explains why they imply the theorem.

## Contributions and citation

Anthropic’s Claude proposed the example and produced an initial proof and draft. OpenAI Codex developed the tangent-direction proof, including the nondegeneracy argument, and prepared the manuscript text, figure, verification code and explanatory notes.

Please cite Jingrui Duan, *Sharpness of the twelve-critical-point bound for the planar Keplerian distance*, with the version and persistent link for the copy used. For the original upper bound and conjecture, cite [Gronchi, Baù and Grassi (2023)](https://doi.org/10.1007/s10569-023-10161-4).
