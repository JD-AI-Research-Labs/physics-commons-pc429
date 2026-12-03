# An exact multifrequency thickness penalty in stratified Maxwell optics

Consider a scalar nonmagnetic dielectric between two vacuum half-spaces. Its transverse profile is uniform and its longitudinal profile may be arbitrarily stratified or measurable. One normally incident polarization gives an exact two-port subsystem of Maxwell's equations. The incoming amplitudes are the right-going wave at the left face and the left-going wave at the right face. The outgoing amplitudes are listed in the corresponding left–right order. **Reference planes are the two physical faces of the device**, so its internal propagation phase is retained. An empty spacer between these planes contributes phase. All lengths below are in units of $1/k_1$, with $k_j=\omega_j/c$.

Suppose $1\le n(z,k_j)\le2$ at the tested, lossless frequencies. For $k_1=1$, $k_2=7/5$ prescribe the full reciprocal unitary scattering matrices
$$
 D_1=\begin{pmatrix}-3/5&4i/5\\4i/5&-3/5\end{pmatrix},
 \qquad D_2=\begin{pmatrix}-3/5&-4i/5\\-4i/5&-3/5\end{pmatrix}.
$$
The exact minima are
$$
 L_1=\pi/4,\qquad L_2=15\pi/28,\qquad L_{12}=5\pi/4
       ={7\over3}\max(L_1,L_2).                              \tag{1}
$$
This compares actual, attained single-frequency optima. Formula (1) holds even if the two index profiles may be selected independently within the stated contrast bounds. The matching joint design is a single homogeneous, nondispersive slab. The result uses the phases of the prescribed operators. These operators have identical reflection and transmission *powers*.

## The winding constraint

At normal incidence $E''+k^2 n^2E=0$ and $E,E'$ are continuous across each ordinary dielectric interface. For a common index scale $N=n_{\max}$ put $u=(E,E'/(kN))^T$. A layer of homogeneous index $n$ and length $d$ propagates this state by
$$
 U=\begin{pmatrix}\cos(knd)&(N/n)\sin(knd)\\
                -(n/N)\sin(knd)&\cos(knd)\end{pmatrix}.        \tag{2}
$$
The exterior wave-to-state matrix at either reference plane is $V=\left(\begin{smallmatrix}1&1\\i/N&-i/N\end{smallmatrix}\right)$. If $T=V^{-1}UV$, the scattering matrix has entries $r_L=-T_{21}/T_{22}$, $r_R=T_{12}/T_{22}$ and $t=1/T_{22}$. These follow from solving the two transfer equations and $\det T=1$. The inverse is unique for $t\ne0$. At $N=2$, $D_1$ therefore requires precisely the rotation $R(\pi/2)$ and $D_2$ requires $R(3\pi/2)$, where $R(\theta)=\left(\begin{smallmatrix}\cos\theta&\sin\theta\\-\sin\theta&\cos\theta\end{smallmatrix}\right)$.

Take the real standing-wave Cauchy datum $u(0)=(1,0)$. Write $u(z)=r(z)(\cos\theta(z),-\sin\theta(z))$ with $r>0$ and $\theta(0)=0$. Uniqueness prevents this solution vector from vanishing. Its absolutely continuous phase obeys
$$
 \theta'=kN[\sin^2\theta+(n/N)^2\cos^2\theta].
$$
Let $n_-=n_{\min}>0$. If a full target fixes $\theta(L)=A$ at an odd positive multiple of $\pi/2$, comparison with the endpoint indices gives the two-sided window
$$
 {A\over kN}\le L\le{1\over kN}\int_0^A
 {d\theta\over\sin^2\theta+(n_-/N)^2\cos^2\theta}
 ={A\over k n_-}.                                             \tag{3}
$$
The last equality follows from the tangent substitution on each quarter turn. The target fixes $A=\alpha+2\pi m$ for a nonnegative integer $m$; the signed output vector distinguishes opposite quarter turns. Formula (3) is a necessary window, so its upper endpoint need not realize the entire matrix. For an arbitrary list of such targets and frequencies, the common length must belong to the intersection of the unions of the windows (3). This constraint uses more information than their first lower endpoints.

For the first independent problem, $A\ge\pi/2$; for the second, $A\ge3\pi/2$. Taking $n=N=2$ attains both individual minima in (1). For a hypothetical common length $L<5\pi/4$, (3) at $k_1$ allows only its first turn, and hence requires $L\le\pi/2$. At $k_2$ even the first permitted turn requires $L\ge15\pi/28>\pi/2$. This proves the joint lower bound. At the explicit common length $5\pi/4$, the $n=2$ slab accumulates $5\pi/2$ and $7\pi/2$, giving exactly the two full matrices. Its internal reflection, transmission and phase are included in (2).

This also explains why using separate dielectric profiles at the samples need not give the maximum of the single-frequency optima. The achievable *sets* of face separations have gaps. For example $D_1$ cannot occur for $\pi/2<L<5\pi/4$. Adding vacuum to an optimal slab changes the scattering phases referred to its physical faces. A different experiment that subtracts an external vacuum phase, pads into a fixed background while keeping the same exterior reference planes, or optimizes only the volume of material implements a different size objective.

A passive local complex permittivity can be included if its lossless values satisfy the same positive dielectric bounds. Exact unitarity at a sampled frequency makes the absorbed power zero for either independent incident excitation. The Poynting identity gives $\int\operatorname{Im}\epsilon(z,\omega)|E(z)|^2dz=0$ with a nonnegative integrand. The two independent scattering solutions have nonzero Wronskian because $t\ne0$, so at each position their electric fields cannot both vanish. Summation gives $\operatorname{Im}\epsilon=0$ almost everywhere. Loss elsewhere in frequency is unrestricted by this argument. Magnetic, anisotropic, gain, nonlocal, surface-sheet and laterally patterned material can require different bounds.

## Stability of the example to error at transparent samples

Assume entrywise errors at most $\sigma$ in each full complex two-port, with a passive lossless dielectric at each sample. Use the same initial datum. The input from the left has amplitude $1/2$ and the left outgoing amplitude is $1/2$. The required right incoming wave is $v^-=(1-r_L)/(2t_R)$, of unit magnitude for either target, and $v^+=t_L/2+r_Rv^-$ is the right outgoing wave. Comparing these equations with their target values bounds the difference of the real output state by
$$
 d=\sqrt{1+N^{-2}}\left({3\over2}+{3\over4/5-\sigma}\right)\sigma .
$$
Indeed $|\Delta v^-|\le(3/2)\sigma/(4/5-\sigma)$ and $|\Delta v^+|\le(3/2)\sigma+|\Delta v^-|$ since $|r_R|\le1$. If $d<1$, the angular error modulo $2\pi$ is at most $\eta=\arcsin d$ by the tangent from the origin to the radius-$d$ disk about the unit target. For $\sigma=10^{-3}$, the first $k_1$ window ends no later than $\pi/2+\arctan(\tfrac12\tan\eta)<1.574$, by the same slow-index integral extended through its quarter turn. The first $k_2$ window begins after $(3\pi/2-\eta)/(2k_2)>1.680$. Every approximate joint design then needs $L\ge(5\pi/2-\eta)/2>3.924$, while the exact independent witnesses have lengths below $1.684$. Approximate unitarity alone does not establish exact transparency, so this tolerance statement uses the lossless-sample assumption explicitly.

## Frequency separation when material dispersion is controlled

Write $U_j(y,x)$ for the state propagator at $k_j$ and let $n_-\le n_j\le N$ be real on the samples. In the above fixed state coordinates its generator is
$$
 A_j=k_j\begin{pmatrix}0&N\\-\epsilon_j/N&0\end{pmatrix},\qquad \epsilon_j=n_j^2.
$$
The largest eigenvalue of its symmetric part is at most $\gamma_j=k_j(N^2-n_-^2)/(2N)$. Hence $\|U_j(y,x)\|_2\le e^{\gamma_j(y-x)}$ for $y\ge x$. If $\|\epsilon_2-\epsilon_1\|_{L^\infty}\le m_{12}$, Duhamel's formula gives
$$
 \|U_2(L,0)-U_1(L,0)\|_2\le
 \left(N|k_2-k_1|+{\min(k_1,k_2)\over N}m_{12}\right)L
 e^{\max(\gamma_1,\gamma_2)L}.                               \tag{4}
$$
For example split $k_2\epsilon_2-k_1\epsilon_1=(k_2-k_1)\epsilon_2+k_1(\epsilon_2-\epsilon_1)$ when $k_2>k_1$; the off-diagonal operator norm is the larger of the two entry magnitudes. This proves a data-dependent necessary bound for every pair of full two-ports with invertible transmission. Source fields and their spatial channels may still be shared.

The two target rotations above have distance two. Keep these full two-port data fixed and set $k_1=1$, $k_2=(4m+3)/(4m+1)$ for integers $m\ge1$. A homogeneous $n=2$ slab at $L=(4m+1)\pi/4$ realizes both, and the individual optima stay bounded. In nondispersive media $m_{12}=0$ and (4) grows into a divergent lower bound as $k_2\downarrow1$. For $a=\max\gamma_j>0$ its explicit value is $a^{-1}W_0(2a/[N|k_2-k_1|])$, where $W_0$ is the positive Lambert inverse. A fixed modulus $m_{12}\le m(|k_2-k_1|)\to0$ also forces divergence. The exact length of these larger nondispersive designs need not equal the displayed homogeneous witness.

A related example survives any change of the exterior phase references. Set $k_2/k_1=(4m+2)/(4m+1)$ and prescribe transmission magnitudes $|t_1|=4/5$ and $|t_2|=1$. The same single $n=2$ slab at $L=(4m+1)\pi/4$ realizes both, and individual witnesses are respectively one quarter-wave slab and a half-wave slab. The fixed-coordinate matrix $V$ above has condition number $N=2$. In any face-to-face realization $T_{22}=1/t$, so
$$
 \|U_2-U_1\|_2\ge
 {\big||t_2|^{-1}-|t_1|^{-1}\big|\over\|V\|_2\|V^{-1}\|_2}
 ={1\over8}.
$$
External vacuum reference phases preserve the transmission magnitudes. Thus (4) gives a diverging nondispersive thickness lower bound even for this power-only pair, whose individual thickness requirements remain bounded. This corollary concerns a different data pair from (1).

## A bounded passive counterexample to a spacing-only divergence

For the *same* two targets, allow the material law to change as the spacing shrinks. The following three-region one-dimensional dielectric keeps a fixed thickness, is transparent throughout the target band, and satisfies a common all-real-frequency bound $1\le\operatorname{Re}n\le|n|\le2$. Thus passivity and this contrast bound do not themselves supply the modulus required in (4).

Take $k_1=1$, $1<r=k_2/k_1\le1.08$, and $L=(1/4+50/9)\pi$. At sample $j$ use index $2$ up to $d_1=\pi/4$ or $d_2=3\pi/(4r)$ respectively, followed by a uniform pad with $n_j=10\pi/[k_j(L-d_j)]$. The pad accumulates $10\pi$ and has identity transfer. Both complete prescribed scattering matrices follow. One has $d_1<d_2$, $n_1=9/5$, and $n_1<n_2<2$ throughout the specified range. There are three fixed spatial intervals bounded by $0,d_1,d_2,L$. The two required regional permittivities $(a,b)$ are respectively $(4,4),(n_1^2,4),(n_1^2,n_2^2)$, so they increase or stay constant from the first to the second frequency.

Here is an explicit causal interpolation with bounded response even *outside* the target band. A constant pair uses that positive instantaneous permittivity. For a strict pair choose $B=5/2$, $p=(a-B)/(b-B)\in(0,1)$, $h=2p/(1-p)^2$, and $u=(\omega^2-\omega_1^2)/(\omega_2^2-\omega_1^2)$. Define
$$
 \epsilon(\omega)=B+(b-B)G_h(u),\qquad
 G_h(u)=\int_1^{1+2h}{\sqrt{h^2-(v-1-h)^2}\over\pi h}\,{dv\over v-u}.
                                                                    \tag{5}
$$
Use retarded boundary values $\omega+i0$. Substitution of $\Omega^2=\omega_1^2+(\omega_2^2-\omega_1^2)v$ expresses (5) as a continuum of Lorentz oscillators with positive oscillator strengths multiplying $(\Omega^2-\omega^2)^{-1}$. Equivalently $\omega\epsilon(\omega)$ is Herglotz for $\operatorname{Im}\omega>0$, since $\omega/(\Omega^2-\omega^2)=[1/(\Omega-\omega)-1/(\Omega+\omega)]/2$ has positive imaginary part there. This is a causal passive linear time-invariant dielectric. Its positive instantaneous background is part of the stated material class.

For $u\le1$ the integral equals $t-\sqrt{t^2-1}$, $t=1+(1-u)/h$. This follows by the semicircle substitution $v=1+h+h\cos\phi$ and the elementary integral of $1/(t+\cos\phi)$. Thus $G_h(0)=p$, $G_h(1)=1$ and the samples equal $a,b$. The spectral density vanishes at the endpoint $u=1$, so that sample remains lossless. The frequency derivative generally diverges at this absorption edge; transparency here includes the endpoint and does not assert analytic continuation through it. For real $u$ inside the absorption continuum the positive-frequency boundary value is $t+i\sqrt{1-t^2}$; above it one has $t+\sqrt{t^2-1}$ for $t<-1$. These formulas give $|G_h|\le1$ globally, with complex conjugation at negative frequencies. Consequently $\operatorname{Re}\epsilon\ge2B-b\ge1$ and $|\epsilon|\le b\le4$. The principal-index inequalities follow from $\operatorname{Re}\sqrt\epsilon=\sqrt{(|\epsilon|+\operatorname{Re}\epsilon)/2}$. Strong absorption may occur outside the prescribed transparent band. This construction imposes no material-independent bound on frequency derivatives, and does not require the instantaneous background to be vacuum. On every target band, all intermediate indices are real and bounded.

## Reproduction and relation to spatial-channel counting

Run `python3 verify_stratified.py` from the repository directory. It uses only Python's standard library. The [recorded output](stratified_output.txt) checks the exact single and common witnesses, the tolerance and separation bounds, and the causal three-region constructions. The sharp minima in (1), the all-frequency material bounds and the necessary winding windows follow analytically.

This result concerns exact face-to-face two-port scattering with positive index contrast in a specified Maxwell geometry. It provides a compatibility penalty even when the spatial channel count and transmission powers are identical at both frequencies. It is not a lower bound against all laterally patterned optical systems or a replacement for the waveguide-mode hypothesis in a lateral overlapping-nonlocality bound. For the two prescribed target matrices above, suitable material dispersion allows bounded-thickness witnesses as the spacing shrinks. The spatial crossing-channel framework is developed by [Miller, *Why optics needs thickness*](https://arxiv.org/abs/2209.03552) and in [*Roadmap on Nonlocality in Photonic Materials and Metamaterials*](https://arxiv.org/html/2503.00519v2).
