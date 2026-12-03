"""Reproduce the passive semicircle interpolation and two slab calculations."""

import cmath
import math


def semicircle(q):
    if abs(q) <= 1:
        return complex(-q, math.sqrt((1 - q) * (1 + q)))
    absolute = abs(q)
    return -math.copysign(1, q) / (absolute + math.sqrt((absolute - 1) * (absolute + 1)))


def band(s, center_sample, h, corrected):
    amplitude = abs(corrected)
    if not amplitude:
        return 0j
    # Subtract the sample before rescaling to retain accuracy near a band edge.
    q = (s - center_sample) / h - corrected.real / amplitude
    return amplitude * semicircle(q)


def interpolate(samples, targets, h):
    values = list(targets)
    for iteration in range(1, 100):
        updated = []
        for i, sample in enumerate(samples):
            tails = sum(band(sample, other, h, values[j]).real
                        for j, other in enumerate(samples) if j != i)
            updated.append(targets[i] - tails)
        change = max(abs(a - b) for a, b in zip(values, updated))
        values = updated
        if change < 5e-16:
            return values, iteration
    raise ArithmeticError("Fixed point did not reach floating-point tolerance")


def susceptibility(s, samples, h, values):
    return sum(band(s, sample, h, value) for sample, value in zip(samples, values))


def reflectance(omega, chi, thickness):
    n = cmath.sqrt(1 + chi)
    r0 = (1 - n) / (1 + n)
    propagation = cmath.exp(2j * n * omega * thickness)
    return abs(r0 * (1 - propagation) / (1 - r0**2 * propagation))**2


def analytic_bound(samples, targets, h):
    spacing = min(abs(a - b) for i, a in enumerate(samples) for b in samples[:i])
    separation = spacing / h
    count = len(samples) - 1
    assert 2 * h < min(samples) and separation > 4 and 2 * count < separation - 1
    return max(map(abs, targets)) * (1 + count / (separation / 2 - 1)) / (1 - count / (separation - 1))


def check_multiple_samples():
    samples = [1., 1.01, 1.02, 1.035, 1.05]
    targets = [0.5, 0, -0.3, 0.1 + 0.2j, 0.4j]
    h = 0.0001
    values, iterations = interpolate(samples, targets, h)
    error = max(abs(susceptibility(s, samples, h, values) - w) for s, w in zip(samples, targets))
    global_bound = analytic_bound(samples, targets, h)
    tested = [s + h * i / 125 for s in samples for i in range(-260, 261)]
    tested.extend(i / 1000 for i in range(2001))
    observed = [susceptibility(s, samples, h, values) for s in tested]
    grid_maximum = max(map(abs, observed))
    assert error < 1e-13 and grid_maximum <= global_bound < 0.75
    assert min(chi.imag for chi in observed) >= 0
    # Independent quadrature of Eq. (2) at an upper-half-plane argument.
    z = 0.35 + 0.6j
    n = 1024
    quadrature = sum(math.sin((k + 0.5) * math.pi / n)**2 /
                     (math.cos((k + 0.5) * math.pi / n) - z) for k in range(n)) / n
    analytic = -z + cmath.sqrt(z*z - 1)
    assert abs(quadrature - analytic) < 1e-13
    print(f"five-point error {error:.3g}, fixed-point iterations {iterations}")
    print(f"whole-axis analytic contrast bound {global_bound:.9f}, grid maximum {grid_maximum:.9f}")
    print(f"independent semicircle quadrature error {abs(quadrature-analytic):.3g}")


def check_slabs():
    thickness = math.pi / (2 * math.sqrt(1.5))
    print("spacing       exact R1       exact R2       Lorentz R1     Lorentz R2")
    for delta in [1e-1, 1e-3, 1e-6, 1e-8]:
        omegas = [1.0, 1.0 + delta]
        samples = [w * w for w in omegas]
        targets = [0.5, 0.0]
        h = (samples[1] - samples[0]) / 100
        values, _ = interpolate(samples, targets, h)
        assert analytic_bound(samples, targets, h) < 0.75
        exact = [reflectance(w, susceptibility(s, samples, h, values), thickness)
                 for w, s in zip(omegas, samples)]
        gamma = delta * delta
        rational = [reflectance(w, (gamma / 2) / ((1-w)*(1+w) - 1j*gamma*w), thickness)
                    for w in omegas]
        assert abs(exact[0] - 1/25) < 1e-14 and exact[1] < 1e-28
        assert rational[0] > 0.03 and rational[1] < 0.1 * delta**2
        print(f"{delta:<13.1e} {exact[0]:<14.8g} {exact[1]:<14.4g} {rational[0]:<14.8g} {rational[1]:.5g}")


if __name__ == "__main__":
    check_multiple_samples()
    check_slabs()
