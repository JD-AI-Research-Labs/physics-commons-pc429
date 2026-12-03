# Exact interpolation with narrow passive oscillator bands

Take the time dependence \(e^{-i\omega t}\), relative permeability 1 and vacuum permittivity normalized to 1. The design variable is a local scalar susceptibility. A designer may choose the distribution of oscillator strengths at each material point. This choice is made once and the resulting constitutive law is linear and time invariant.

## Finite sample interpolation with explicit estimates

Let \(s_j=\omega_j^2>0\) be distinct and finite in number. Given complex \(w_j\) with \(\operatorname{Im}w_j\ge0\) and \(A=\max_j|w_j|<C\), there exists a causal passive susceptibility such that

\[
 \chi(\omega_j)=w_j,\qquad
 \sup_{\omega>0}|\chi(\omega)|\le C,\qquad
 \chi(z)=O(|z|^{-2})\quad (|z|\to\infty).
 \tag{1}
\]

The spectral measure is absolutely continuous, supported inside the union of arbitrarily small neighborhoods of the sampled squared frequencies. Susceptibility is finite and continuous on the entire real frequency axis. At a real target its loss is zero. The same choice of bandwidth works for a family of target lists with a common upper bound \(A<C\).

**One band.** For a complex squared-frequency variable \(q\), define

\[
 m(q)=\frac1\pi\int_{-1}^1\frac{\sqrt{1-v^2}}{v-q}\,dv
     =-q+\sqrt{q^2-1},
 \qquad \sqrt{q^2-1}\sim q\quad(q\to\infty).
 \tag{2}
\]

The equality follows by setting \(v=\cos\theta\) in the integral or by matching the jump across the segment and the value at infinity. Its boundary value from above at a real \(q\in[-1,1]\) is \(-q+i\sqrt{1-q^2}\), of unit modulus. For real \(|q|>1\), \(m\) is real and

\[
 |m(q)|=\frac{1}{|q|+\sqrt{q^2-1}}\le\frac1{|q|},
 \qquad |m'(q)|=\frac{|m(q)|}{\sqrt{q^2-1}}.
 \tag{3}
\]

For half-width \(h>0\), desired imaginary part \(b_j=\operatorname{Im}w_j\) and adjustable real part \(x_j\), put \(a_j=|x_j+i b_j|\), \(c_j=s_j+h x_j/a_j\) and

\[
 B_j(s)=a_j\,m\!\left(\frac{s-s_j}{h}-\frac{x_j}{a_j}\right).
 \tag{4}
\]

Set \(B_j=0\) if \(a_j=0\). Its value at \(s_j+i0\) equals \(x_j+i b_j\). Its absorption density is supported in \([c_j-h,c_j+h]\subset[s_j-2h,s_j+2h]\).

**Remove cross-talk exactly.** For \(M\ge2\) put \(d=\min_{j\ne k}|s_j-s_k|\) and \(L=d/h\). Choose \(L>4\) and \(2h<\min_j s_j\). Other bands give only real tails at \(s_j\). Define the real map

\[
 T_i(x)=\operatorname{Re}w_i-\sum_{j\ne i} B_j(s_i).
 \tag{5}
\]

At any off-diagonal node the absolute argument in (4) is at least \(L-1>3\). In differentiating with respect to \(x_j\), one has \(|\partial a_j/\partial x_j|\le1\) and \(a_j|\partial(x_j/a_j)/\partial x_j|=b_j^2/a_j^2\le1\). Equations (3) and (4) therefore give a Lipschitz bound \(2/(L-1)\) for each off-diagonal summand. When \(b_j=0\), the two one-sided formulas meet continuously at \(x_j=0\) and have the same bound. The map on \(\mathbb R^M\) with the maximum norm is a contraction as soon as \(2e<1\), where \(e=(M-1)/(L-1)\). Its unique fixed point gives \(\sum_j B_j(s_i+i0)=w_i\) exactly. If \(M=1\), a single band gives the requested value with any sufficiently small \(h\).

**Control the whole real axis.** Write \(a_{\max}=\max_j a_j\) at the fixed point. The first estimate in (3) shows \(\max_i|x_i-\operatorname{Re}w_i|\le e\,a_{\max}\), hence \(a_{\max}\le A/(1-e)\). At any real \(s\) choose a nearest \(s_i\). All the other sample centers have distance at least \(d/2\) from \(s\), so their band arguments have absolute value at least \(L/2-1\). Thus

\[
 \sup_{s\in\mathbb R}\left|\sum_j B_j(s+i0)\right|
 \le A\,\frac{1+(M-1)/(L/2-1)}{1-(M-1)/(L-1)}.
 \tag{6}
\]

This expression tends to \(A\) as \(h\downarrow0\). Pick \(h\) so (6) is at most \(C\).

**Causality and passivity.** Define \(\chi(z)=\sum_j B_j(z^2)\) using (2). In ordinary frequency this is a superposition of Lorentz oscillators,

\[
 \chi(z)=\int_0^\infty\frac{d\nu(t)}{t-z^2},\qquad
 d\nu(t)=\sum_{j:a_j>0}\frac{a_j}{\pi}
 \sqrt{\left[1-\left(\frac{t-c_j}{h}\right)^2\right]_+}\,dt .
 \tag{7}
\]

Here \([u]_+=\max(u,0)\). Equation (7) is analytic for \(\operatorname{Im}z>0\), has the real-time symmetry \(\chi(-\bar z)=\overline{\chi(z)}\), and has the stated high-frequency limit with total oscillator strength \(h\sum_j a_j/2\). The average of \((\sqrt t-z)^{-1}\) and \((-\sqrt t-z)^{-1}\) is \(z/(t-z^2)\). Each term has positive imaginary part in the upper half-plane. Hence \(z\chi(z)\) is a Herglotz function. Equivalently, each oscillator has the retarded kernel \(\mathbf1_{u>0}\sin(\sqrt{t}u)/\sqrt{t}\) and stores nonnegative energy. Summing with \(d\nu\ge0\) gives the passive causal polarization response. The vacuum contribution in \(\varepsilon=1+\chi\) preserves passivity. This construction allows arbitrarily fine structure in the loss spectrum.

## A common structure and fixed scattering planes

For spatially varying data use the same \(h\) and solve (5) at each design point. The fixed-point iterates starting from zero are continuous in the real and imaginary target values. For the summands in (5) this includes the origin, where their magnitude is bounded by \(a_j/(L-1)\). The uniform contraction preserves measurability, and continuous spatial input also gives continuous susceptibility values at any fixed real frequency by continuity of (2) including its band edges. Where every target value is zero the fixed point is zero. All individually prescribed dielectric profiles on a common design domain are therefore realized exactly at their corresponding frequencies, with the contrast allowance in (1). When their outgoing Maxwell problems are well posed, the full frequency-by-frequency scattering operators agree, including phase, for the same exterior medium, sources, ports and *fixed* reference planes. The bandwidths, oscillator centers and local spectra may be design variables. A mask made with an externally specified material palette imposes further constraints.

The construction also bounds the ordinary refractive index. For \(C<1\), \(\operatorname{Re}\varepsilon\ge1-C>0\) at every positive frequency. The physical square root obeys \(|n|\le\sqrt{1+C}\) and \(|n-1|\le C/(1+\sqrt{1-C})\), since \(n-1=\chi/(n+1)\) and \(\operatorname{Re}n\ge\sqrt{1-C}\). Equation (1) with \(A<C\) specifically bounds \(|\chi|\). The endpoint case \(A=C\) requires a sharper interpolation argument.

## Fixed reflectance contrast at arbitrarily close frequencies

Fix \(\omega_1=\Omega>0\) and any \(\omega_2=\Omega+\Delta\), \(\Delta>0\). Fill one uniform vacuum-embedded plane slab of fixed thickness \(\ell=\pi c/(2\sqrt{3/2}\,\Omega)\) using (1) with \(w_1=1/2,\ w_2=0,\ C=3/4\). Both sampled indices are real. At the first frequency the slab is a quarter wave of index \(\sqrt{3/2}\). At the second it is vacuum. With fixed front and back reference planes the normal-incidence power reflectances are

\[
 R(\Omega)=\left(\frac{3/2-1}{3/2+1}\right)^2=\frac1{25},
 \qquad R(\Omega+\Delta)=0 .
 \tag{8}
\]

This holds exactly for each positive spacing, with one time-invariant material per spacing, and global \(\operatorname{Re}\varepsilon\ge1/4\). A common modulus of continuity of reflection as a function of sample spacing cannot follow from fixed thickness and this global contrast bound alone.

A *single damped oscillator* already gives a spacing-independent positive limiting contrast. Put \(\gamma=\Delta^2/\Omega\le\Omega\) and

\[
 \chi_\gamma(z)=\frac{\gamma\Omega/2}{\Omega^2-z^2-i\gamma z}.
 \tag{9}
\]

The Lorentz equation has positive oscillator strength, positive damping and poles in the lower half-plane. Its maximum magnitude on the real axis is \(1/(2\sqrt{1-\gamma^2/(4\Omega^2)})\le1/\sqrt3\), by minimizing the squared denominator as a quadratic in \(\omega^2\). At \(\Omega\) it gives \(i/2\) exactly. At \(\Omega+\Delta\) its magnitude is bounded by \(\gamma\Omega/[2\Delta(2\Omega+\Delta)]\to0\). For any fixed slab thickness \(\ell>0\), the Fresnel amplitude \(r=r_0(1-u)/(1-r_0^2u)\) has \(r_0=(1-n)/(1+n)\), \(u=\exp(2in\omega\ell/c)\). At the first sample \(r_0\ne0\) and \(|u|<1\), so the power reflection is a fixed positive number. At the second \(r\to0\). This alternative uses a smooth rational response and strict temporal damping for each device.

## Comparison with previous bounds

Miller, in Roadmap §34, pp. 1686–1687, explains temporal reuse of a spatial channel and identifies the multifrequency limits left open by his single-frequency approach. The hypothetical maximum spatial mode count is a separate premise there. The constitutive construction above addresses the material compatibility of finite point samples. [Roadmap, §34](https://dabm.stanford.edu/wp-content/uploads/2025/06/J303.pdf#page=143)

Shim, Kuang, Lin and Miller formulate a common binary geometry in Eq. (1). The available susceptibility in each scenario is specified and the material/vacuum mask is shared. Their cross-scenario constraints, Eq. (4), and the reflection bounds of §3.1, Fig. 3, are derived with that geometry constraint. A different dispersive dielectric may be selected at each point in (7). The single homogeneous slab (8) reuses the same physical volume and chooses its material as a function of the desired frequency pair. [Original paper, Eqs. (1), (4) and Fig. 3, accepted 2023 and published 2024](https://millergroup.yale.edu/sites/default/files/files/2024_1-Shim.pdf)

Positive-resonance representations and the importance of bandwidth, electron density and allowed dispersion for refractive-index bounds are established in Shim, Monticone and Miller. Equation (7) uses the same physical oscillator representation. The interpolation and explicit estimates (3)–(6) specify the extra step needed for exact prescribed values with a global contrast allowance. Positive-bandwidth specifications and a fixed spectral linewidth budget are additional design information. [Shim, Monticone and Miller, *Fundamental limits to the refractive index of transparent optical materials*](https://arxiv.org/abs/2103.15697)
