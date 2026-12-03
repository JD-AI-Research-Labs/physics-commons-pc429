# Exact passive interpolation at a bounded material contrast

## What geometry is shared?

Fix the exterior medium, port fields and their reference planes, a design region $V$, and finitely many distinct positive frequencies. Assume spatially local, scalar, nonmagnetic dielectrics. At each position the designer may specify an arbitrary passive causal frequency response obeying the same contrast bound. Spatially different positions may have different responses. There is no prescribed material palette, linewidth, transparency band, bound on the number of internal material oscillations, or fabrication feature size. Use the same notion of a well-posed outgoing scattering solution for each individual design and for the joint one.

**Fixed-region theorem.** In the material classes below, a tuple of full Maxwell scattering maps is attainable in $V$ if and only if each map is individually attainable in $V$. Equality holds for the whole maps, including their phases. It applies also to selected blocks, prescribed tolerances and simultaneous illumination by multiple port modes. It does not assert that every contractive map is a dielectric scattering map.

For each frequency choose the permittivity profile of one individually feasible design, on the same region and with the same exterior. Interpolate these profiles pointwise by the following construction. At each sample the spatial Maxwell equation, boundary and outgoing condition are exactly those of the corresponding successful design, so every incident field yields the same scattered field. The converse follows by using the common design at just one frequency.

## A bounded material interpolant, including boundary values

Let $s_j=\omega_j^2>0$. First use the closed material cap

$$
 \epsilon= e+a w,\qquad |w|\le1,\quad \operatorname{Im}w\ge0,
 \qquad e\ge1,\quad a>0.
$$

The cap applies to every positive real frequency. The targets may lie exactly at the contrast ceiling, and lossless target values are allowed. The high-frequency permittivity in this construction is $e$. With $e=1$ the susceptibility has zero high-frequency limit. Alternatively $e-a>0$ keeps the real permittivity positive everywhere. Define the conformal map from the upper half of the unit disk onto the upper half-plane and its inverse by

$$
 g(w)=\frac{w}{1+w^2},\qquad
 f(h)=\frac{2h}{1+\sqrt{1-4h^2}} .
$$

The square root is continued from $h=0$ through the upper half-plane with value $+1$ at zero. Indeed $\operatorname{Im}g(w)=(1-|w|^2)\operatorname{Im}w/|1+w^2|^2$. The quadratic has reciprocal roots, only one of which is in the open unit disk. The diameter and semicircle map one-to-one onto the extended real line taken along the boundary, with $g(i)=\infty$. Near $h=0$ the inverse is real for real arguments.

We construct $h(s)=\int d\nu(t)/(t-s)$ for a finite nonnegative measure supported in a compact subset of $(0,\infty)$, so that its upper boundary values at the nodes are the specified $c_j=g(w_j)$. Its total mass can be as small as desired. Here is a constructive proof. For every finite target put a narrow symmetric triangular density around $s_j$, of height $\operatorname{Im}c_j/\pi$ at the node. Choose disjoint positive support intervals. The imaginary upper boundary value there is $\pi$ times the density. The triangle's own principal-value real part vanishes by symmetry. All other triangles contribute real values. For each infinite target add a small positive atom exactly at that node. Its boundary value tends to infinity in the extended plane. All these masses can be made arbitrarily small, and their real contributions at the other nodes remain bounded as the supports shrink.

At the finite targets let $b_j$ be the remaining real corrections. For each such node put an atom of mass $d|x_j|$ at $s_j+d\,\mathrm{sign}(x_j)$, omitting zero masses. Its exact contribution at its own node is $x_j$. With $D$ the least node separation, choose $0<d<\min(s_j)/2$ and $d<D/2$ (no separation restriction is needed for a single node). At any other finite node its contribution, as a function of $x_j$, is continuous, piecewise linear, with absolute slopes bounded by $d/(D-d)$. Hence the sum of off-diagonal terms $T(x)$ has supremum-norm Lipschitz constant at most $(M-1)d/(D-d)$. Choose this below $1/2$. The contraction $x=b-T(x)$ has a unique real solution, of norm at most $2\|b\|_\infty$. By decreasing $d$ the mass of all correcting atoms can be made arbitrarily small. For an infinite target the other contributions are regular at that node and cannot remove its pole.

Choose the supports and masses so that $0\le h(s)\le h(0)<1/2$ for all $s\le0$, which is possible since all supports stay a fixed positive distance from zero. Define

$$
 \epsilon(z)=e+a f(h(z^2)),\qquad \operatorname{Im}z>0 .
$$

Across negative real $s$ use the analytic reflection of $f(h(s))$; in the lower half $s$-plane use its complex-conjugate reflection. This specifies an analytic frequency response through the positive imaginary $z$-axis and gives the physical reality symmetry. On the positive real frequency axis it achieves all targets and lies in the prescribed closed cap. At support endpoints and atoms the upper boundary values exist. Infinity in $h$ maps to $w=i$. The identically zero measure gives the constant material.

**Passivity.** $a f(h(s))$ is a Herglotz function of $s$, real on the negative axis, real outside a compact set of positive $s$, and $O(1/s)$ at infinity. Its Herglotz representation therefore has the form $\int d\mu(t)/(t-s)$ with finite positive measure supported on the positive axis. In particular $z[\epsilon(z)-1]$ has nonnegative imaginary part for $\operatorname{Im}z>0$: the instantaneous term is $(e-1)z$, and $z/(t-z^2)$ is half the sum of $1/(\sqrt t-z)$ and $1/(-\sqrt t-z)$. Thus the constructed dielectric is a passive causal electromagnetic material. Bounds on linewidth or oscillator species would be additional assumptions. For the relation of passivity to these representations see [Gustafsson and Sjöberg](https://doi.org/10.1088/1367-2630/12/4/043046).

**Spatial profiles.** For piecewise constant inputs apply the scalar construction on their common refinement. For measurable profiles one may always choose the first widths and masses in a fixed decreasing dyadic sequence which meet the displayed strict conditions, handling the set of indices with $w_j=i$ separately. Each contraction iterate is measurable in the material data, as is its limit. The resulting dielectric stays uniformly within the cap. No spatial smoothness is asserted for arbitrary measurable inputs.

## Index contrast and other material domains

The proof uses only a conformal bijection $f$ from the upper half-plane onto the allowed open set of complex permittivities. It suffices that the allowed set is a bounded Jordan domain in the upper half-plane with a real boundary interval containing the chosen $e\ge1$ in its relative interior. By the Riemann mapping and boundary extension theorems, choose $f(0)=e$ and select the image of infinity on the boundary away from $e$. The map is real analytic across a neighborhood of zero by Schwarz reflection. Use $c_j=f^{-1}(\epsilon_j)$, the same positive measure construction, and $\epsilon(z)=f(h(z^2))$. In the passivity proof replace $a f(h)$ by $f(h)-e$. This handles the **entire closed material domain**, not only a smaller inscribed disk.

For example specify an index cap $|n-n_b|\le a<n_b$ in the upper half index plane with $n_b\ge1$. Its square is a Jordan domain of this type since squaring is injective for $\operatorname{Re}n>0$, so take $e=n_b^2$. For the modulus bound $|n|\le n_{\max}$ and the passive branch $\operatorname{Re}n,\operatorname{Im}n\ge0$, the permittivity domain is simply an upper half disk of radius $n_{\max}^2$ about zero; choose any $1\le e<n_{\max}^2$ interior to its real diameter. Additional restrictions such as a minimum positive real index can likewise be enforced when the resulting permittivity domain has the stated shape. The argument permits losses between or at sample frequencies. A requirement of zero loss throughout a common *interval* changes the interpolation problem.

## Size, and the role of the reference planes

For a family of fixed-reference design problems indexed by size $L$, let $A_j$ be the set of sizes at which the $j$th map is individually feasible. In the free material class above the **exact** joint set is $\bigcap_j A_j$. If design regions are nested and the exterior can fill unused space without changing the map at the same reference planes, then the sets are upward closed. For finitely many frequencies the infimum of the intersection is $\max_j\inf A_j$, including open endpoints and unattained infima (empty sets have infinite infimum). This result compares true single-frequency optima. The ONL lower bound for each of those optima may itself be loose.

For moving reference planes fixed to the device faces, enlarging the device can change the specified transmission phase. The $A_j$ need not be intervals extending to infinity from their minima. Their intersection may start strictly above every separate infimum. [Exact slab example](stratified.md). A common fixed material catalogue or binary pattern can instead invalidate pointwise interpolation even on a fixed region. Shim and colleagues obtain bounds in precisely such common-pattern problems. [Published multi-frequency bounds](https://doi.org/10.1515/nanoph-2023-0630).
