# A thickness penalty visible in the reflected intensity

The following certificate concerns a common dielectric profile, fixed external reference planes and a reflection measurement. A moving transmitted phase reference is unnecessary. Shim, Kuang, Lin and Miller previously computed multifrequency reflection-contrast thickness bounds for shared binary structures. Here an analytic operator-norm inequality gives an elementary certificate for a continuum of allowed index values and a family with exact feasible witnesses. [Prior work, especially Fig. 3](https://doi.org/10.1515/nanoph-2023-0630).

## Bound for an entire matrix of returned amplitudes

At normal incidence on a slab in vacuum, suppose the transverse electric field obeys $E''+k^2 Q(z,k)E=0$ on $[0,L]$. This includes an arbitrary scalar stratification and two coupled physical polarizations when the permittivity is block diagonal between normal and transverse directions. Take $Q(z,k_j)$ Hermitian with eigenvalues between $1$ and $N^2$ at the sampled frequencies. Define the two-component state $(E,E'/k)$ (each component may have several polarizations). Its transfer equation has generator

$$
 k_j A_j(z)= k_j\begin{pmatrix}0&I\\-Q(z,k_j)&0\end{pmatrix},
$$

The largest eigenvalue of the Hermitian part of $A_j$ is at most $b=(N^2-1)/2$. Integration of the squared norm gives $\|U_j(z,t)\|\le e^{b k_j(z-t)}$ for $z\ge t$. Duhamel's identity and $\|A_j\|\le N^2$ give, with $k_2>k_1$ and $d=\mathop{\rm ess\,sup}_z\|Q(z,k_2)-Q(z,k_1)\|$,

$$
 \|U_2(L,0)-U_1(L,0)\|
 \le L\,[N^2(k_2-k_1)+k_1 d]\,e^{b k_2 L}=:B(L).
$$

The material term follows by adding and subtracting $k_1 A_2$. For a nondispersive common profile it vanishes. An independent upper bound on the material variation between samples may be used for $d$.

The transformation to forward and backward vacuum plane-wave amplitudes is unitary up to a common scalar. Let $T_j$ be the resulting transfer matrix from left to right with blocks $T_{ab,j}$. Conservation of power gives $T_j^\dagger J T_j=J$ for $J=\operatorname{diag}(I,-I)$. The right-side outgoing condition yields $R_j=-T_{22,j}^{-1}T_{21,j}$ for the reflection operator at the fixed left plane. The indefinite unitary identity gives $T_{22,j}^\dagger T_{22,j}\succeq I$, and the physical reflection is contractive. Subtract the equations $T_{22,j}R_j=-T_{21,j}$ to get

$$
 \|R_2-R_1\|\le (1+\min(\|R_1\|,\|R_2\|))B(L).
$$

Either choice of reference index in the subtraction is valid. In particular a matrix of reflected spatial or polarization amplitudes gives a computable lower bound by inversion of the increasing right hand side. Apply the inequality to each pair of frequencies and maximize over pairs. A sharp design optimum is not claimed for this inequality.

## Example comparing with actual one-frequency designs

Set $N=2$, $k_1=1$ in the chosen length unit, and $k_2=202/201$. Require $|r(k_1)|=3/5$ and $r(k_2)=0$. One can also specify the more restrictive complex reflection coefficients $-3/5$ and zero. The same thickness bound and witnesses apply to both specifications. The first is realized by a homogeneous index-two layer of thickness $\pi/4$. The second is realized by vacuum. Padding the structure with vacuum on its right leaves the complex reflection at the fixed left reference plane unchanged. This design family is nested in $L$.

For any common nondispersive profile $1\le n(z)\le2$, $\|T_{21,2}\|=0$ because $r(k_2)=0$. In the scalar case unitarity gives $|T_{21,1}|=|r_1|/\sqrt{1-|r_1|^2}=3/4$. Consequently

$$
 \frac34\le4(k_2-k_1)L\,\exp\!\left(\tfrac32 k_2 L\right).
$$

The positive root exceeds $\pi/4$. The common device therefore needs *strictly more thickness* than the maximum of the two true individual minima, even if the reflection phase is discarded. The joint target is attainable. A homogeneous index-two slab of thickness $201\pi/4$ has phase $201\pi/2$ at $k_1$ and $101\pi$ at $k_2$, giving exactly the requested reflections. The long homogeneous design supplies an upper bound on the joint optimum. The discrepancy between these two bounds is explicit.

More generally take $k_2/k_1=(2m+2)/(2m+1)$ and the same two reflection targets. The separate witnesses stay fixed. A simultaneous homogeneous witness has thickness $(2m+1)\pi/(4k_1)$. The proven lower bound grows without bound as $m$ increases. With unrestricted frequency variation $d$ need not tend to zero uniformly in the chosen material family, and [the passive interpolation construction](material.md) allows a different conclusion. The [phase-sensitive slab](stratified.md) instead has an exactly known common optimum under its face reference convention.
