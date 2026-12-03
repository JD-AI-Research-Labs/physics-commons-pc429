# Finite-frequency spatial cut capacity of a causal passive network

Fix a dividing surface and a port convention. Local networks on either side may have any finite number of internal degrees of freedom. A cut link carries one power-normalized scalar modal amplitude in its specified direction at each frequency. All processors are linear and time invariant. This model isolates the spatial interface resource from the cost of building the local processors. Miller's overlapping nonlocality counts independent cross-cut transmissions of a specified spatial transformation, with the two directions distinguished in its channel accounting. [Miller, *Why optics needs thickness*](https://doi.org/10.1126/science.ade3395)

## Exact directed-cut theorem

Let \(T_j:\mathbb C^n\to\mathbb C^m\) be contractions prescribed for the map from the left inputs to the right outputs at \(M\) distinct real frequencies. The minimum number of forward cut modes in a causal passive linear network for these data is
\[
 r=\max_{1\le j\le M}\operatorname{rank}T_j. \tag{1}
\]
Reciprocal matched multiports are permissible when the reverse transformation is free or prescribed to be the transpose in reciprocal power-normalized bases. Real-rational transfer matrices are possible with the usual conjugate-frequency compatibility. The theorem includes exactly unit singular values and arbitrarily close, distinct sample frequencies.

**Necessity.** With right-side external input zero, the received right-side output factors through the vector of all incoming forward amplitudes on the cut. For a well-posed linear network, including one with internal reflections, the forward amplitudes are linear functions of the left input at each sample. Thus the cross-transfer rank is at most the dimension of that vector. One can equivalently take a stable limiting transfer at isolated removable interconnection singularities, since rank at most \(r\) is closed.

**Exact rational interpolation at the boundary.** Use a disk variable \(z\) and distinct nodes \(t_j\in\partial\mathbb D\). For any rectangular contraction data \(V_j\) of common size define
\[
 \ell_j(z)=\prod_{k\ne j}(z-t_k),\qquad
 S(z)=\sum_j|\ell_j(z)|^2\quad(|z|=1).
\]
The polynomials have no common zero, so \(S>0\). The scalar Fejér–Riesz theorem yields an outer polynomial \(d\) of degree at most \(M-1\), with \(d(0)>0\) and \(|d|^2=S\) on the circle. Strict positivity excludes zeros of \(d\) on the circle. Put
\[
 b_j=\ell_j/d,\qquad
 w_j(z)=\left[\frac{b_j(z)}{b_j(t_j)}\right]^2,\qquad
 V(z)=\sum_j w_j(z)V_j. \tag{2}
\]
The normalizing factors \(b_j(t_j)\) have unit modulus. Consequently \(w_j(t_k)=\delta_{jk}\) and \(\sum_j|w_j(z)|=\sum_j|b_j(z)|^2=1\) on the unit circle. The weights can be complex. The triangle inequality gives \(\|V(z)\|\le1\) there, and the maximum principle applied to scalar matrix elements gives the disk bound. The common denominator divides \(d^2\), and numerator and denominator degrees are at most \(2(M-1)\). There is no pole in the closed disk. This proves an exact boundary interpolation with a global operator-norm bound, even for multiple norm-one samples. [Dritschel and Woerdeman, single-variable Fejér–Riesz factorization](https://doi.org/10.1090/S0002-9947-05-03814-6)

Choose \(z=(s-a)/(s+a)\), \(a>0\), in the Laplace right half-plane and \(t_j=(i\omega_j-a)/(i\omega_j+a)\). The resulting proper rational transfer is analytic in the closed right half-plane including its point at infinity. Its impulse response is causal, with exponentially decaying tail and possible instantaneous feedthrough. Contractivity on the imaginary axis together with Plancherel bounds total outgoing energy by incoming energy. Causality gives the corresponding inequality up to every finite time for zero initial state by truncating the input. If strict properness is desired for finite physical samples, add the unused node \(z=1\) with target zero. Formula (2) also has a filter-bank implementation in this abstract model. Split an input into the parallel local signals \(b_j(z)x\), apply \(V_j\) to each, and combine them with the row filters \(b_j(z)/b_j(t_j)^2\). The splitter column and combiner row both have norm one on the circle.

For conjugation-invariant nodes, \(S(\bar z)=S(z)\), and uniqueness of the normalized outer factor gives real polynomial coefficients for \(d\). The weights for conjugate nodes are conjugates under \(z\mapsto\bar z\). With \(V_{\bar j}=\overline{V_j}\), formula (2) therefore has real coefficients. Include the mirrored data if only positive frequencies have been specified. Real nodes require real data in these bases.

**Sufficiency.** At each sample choose singular-value factors \(T_j=Y_j X_j\) through \(\mathbb C^r\), padding unused directions with zeros and splitting each singular value into its two square roots. Then both \(X_j:\mathbb C^n\to\mathbb C^r\) and \(Y_j:\mathbb C^r\to\mathbb C^m\) are contractions. Interpolate the entire encoder matrix \(X\) and the entire decoder matrix \(Y\) by (2). The left processor sends \(X(s)x\) over the same \(r\) forward modes at all frequencies, and the right processor produces \(Y(s)X(s)x\). Both processors and their cascade are passive. The construction permits different singular subspaces and ranks at different frequencies. Choose conjugate singular factors at paired nodes and real SVDs at real nodes when enforcing reality. For \(r=0\) no crossing link is needed. A specified equal propagation delay \(\tau\) on the links can be included by incorporating the inverse phase \(e^{i\omega_j\tau}\) into \(Y_j\) for interpolation. The physical delay is then explicit in the cascade.

For a matched reciprocal realization, replace a local rectangular transmission \(X\) by the square two-sided scattering matrix with zero diagonal blocks and off-diagonal blocks \(X\) and \(X^T\). Its singular norm is \(\|X\|\), and it is symmetric. Do the same for \(Y\). Interconnecting the matched internal ports introduces no reflection. The reverse transfer is \(X^TY^T\), the transpose of the forward transfer at the same frequency. A specified reverse transfer violating this equality requires a different port or reciprocity model.

If a spectral-norm error at most \(\varepsilon_j\) is allowed in the designated cross block, (1) becomes \(\max_j\#\{k:\sigma_k(T_j)>\varepsilon_j\}\). The lower bound is the best rank-approximation bound and the upper bound follows by interpolating the singular-value truncations. This statement concerns that specified error metric on the cross block.

## Complete one-way maps, including prescribed local input–output blocks

Suppose the full contraction at sample \(j\) is
\[
 T_j=\begin{pmatrix}A_j&0\\ C_j&D_j\end{pmatrix}
\]
in left/right port order. Even with both same-side blocks prescribed, the exact forward cut requirement is \(\max_j\operatorname{rank}C_j\).

At one sample write \(E=(I-A^*A)^{1/2}\), \(F=(I-DD^*)^{1/2}\). The contraction inequality says
\[
 \sup_y\{\|Cx+Dy\|^2-\|y\|^2\}\le\|Ex\|^2.
\]
Using a singular-value decomposition of \(D\), the supremum is infinite if \(Cx\notin\operatorname{Ran}F\) and otherwise equals \(\|F^+Cx\|^2\), where \(F^+\) is the pseudoinverse. In each singular coordinate with singular value \(s<1\), maximizing \(|u+sy|^2-|y|^2\) gives \(|u|^2/(1-s^2)\); when \(s=1\) finiteness forces \(u=0\). Zero singular directions give the same rule with \(s=0\). Consequently the map \(\Gamma Ex=F^+Cx\), set to zero on \((\operatorname{Ran}E)^\perp\), is a well-defined contraction of rank \(\operatorname{rank}C\), and \(C=F\Gamma E\). Factor \(\Gamma=YX\) as above. The two local contractions are now
\[
 x\longmapsto(Ax,XEx),\qquad (v,y)\longmapsto FYv+Dy .
\]
The first uses \(\|Ax\|^2+\|Ex\|^2=\|x\|^2\). For the second, \(FYY^*F+DD^*\le F^2+DD^*=I\). Only \(v\) traverses the cut. Interpolating each complete local matrix by (2) preserves the joint contraction conditions and gives exactly the desired full matrices at the samples.

## Networks with reflection or feedback

The following extension treats a broader class of full maps without assuming a one-frequency rank formula for every possible port constraint. Fix a nested family of interface port layouts, indexed by capacity \(c\), with fewer ports embedded into a larger layout by matched unused ports. For each frequency let \(c_j\) be the true minimum static cut capacity for the entire prescribed scattering matrix in the following abstract architecture. The two sides consist of arbitrary finite-dimensional contractive multiports. Their internal ports are connected by the fixed lossless wiring, and the static feedback equations must be uniquely solvable. For this architecture the exact shared finite-frequency capacity is \(\max_j c_j\).

Necessity is restriction to a sample. For sufficiency, select static realizations at each sample, pad to the largest layout and gather all devices on each side into its local scattering matrix. Interpolate each *entire* local multiport by (2). To ensure well-posed feedback between samples, multiply each interpolant by the rational peak function
\[
 h(z)=\sum_j\frac{t_j+z}{t_j-z},\qquad p(z)=\frac{h(z)}{1+h(z)}.
\]
In the open disk \(\Re h>0\), so \(|p|<1\). On the circle away from the nodes \(h\) is purely imaginary and finite, giving the same strict inequality. At each node the simple pole of \(h\) cancels and \(p(t_j)=1\). Thus the internal scattering loop is strictly contractive off the sample set and the internal inverse exists there by a Neumann series. At the samples it exists by the chosen static realizations. The resulting transfer is rational and analytic on the closed disk. Summing the two local energy inequalities cancels energy on the wired internal ports and proves external passivity. Real or symmetric local sample matrices retain the corresponding symmetries under conjugation-compatible interpolation or transpose. For a real-realization claim, the static factorizations at conjugate nodes must be conjugate and those at real nodes real.

The layout must be specified. Two independently fixed directed bundles with capacities \(r_\to,r_\leftarrow\) obey separate directional rank constraints. For example, requiring one channel in opposite directions at two different frequencies costs two fixed one-way links under that allocation rule. A single bidirectional physical guide offers a different resource. Equation (1) applies to a designated cross block. The feedback construction gives a shared-layout result for full scattering matrices, with each \(c_j\) defined for that same layout. In particular it does not identify a sum of arbitrary off-diagonal block ranks with the static cost of every full passive network.

## Relation to a dielectric thickness bound

The interpolation constructs local banks of filters and mixers of unrestricted complexity. Closer sample frequencies can force longer local memory: for a stable proper continuous-time transfer with impulse tail \(f(t)\) and constant feedthrough, \(\int_0^\infty t\|f(t)\|dt\ge\|T_j-T_k\|/|\omega_j-\omega_k|\), by \(|e^{-i\omega_jt}-e^{-i\omega_kt}|\le|\omega_j-\omega_k|t\). No uniform pole margin, storage, energy density, material oscillator strength, local volume, or allowed susceptibility profile was imposed on those banks. The network theorem therefore establishes optimality of the maximum for its specified *spatial cut resource*. Realization by one bounded-contrast Maxwell dielectric of a given thickness is an additional material and geometric question. [Roadmap on Nonlocality in Photonic Materials and Metamaterials](https://arxiv.org/abs/2503.00519)

Run `python3 -IB verify_channels.py` to reproduce [channels_output.txt](channels_output.txt). The check uses three nonuniformly spaced boundary nodes, ranks \(1,2,2\), complex singular vectors and a real-rational symmetry constraint. Its sampled norm test complements the analytic bound (2).
