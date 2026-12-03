"""Exercise the closed-cap passive material construction including its rim."""

import cmath
import math


def triangle(center, width, height, s):
    """Upper boundary Cauchy transform of a triangular absorption density."""
    u = complex(s - center)
    if height == 0:
        return 0j
    if abs(u) > 2 * width:
        ratio = width / u
        terms = [2 * ratio**(2*m + 1) / ((2*m + 1) * (2*m + 2))
                 for m in range(28)]
        return -height * sum(terms)

    def x_log_x(value):
        if value == 0:
            return 0j
        if value.imag == 0:
            value = complex(value.real, -0.0)
        return value * cmath.log(value)

    return height * (x_log_x(width-u) + x_log_x(-width-u)
                     - 2*x_log_x(-u)) / width


def half_disk(h):
    if h is None:
        return 1j
    if h.imag == 0 and abs(h.real) > 0.5:
        return complex(1 / (2 * h.real),
                       math.sqrt(1 - 1 / (4 * h.real**2)))
    root = cmath.sqrt(1 - 2*h) * cmath.sqrt(1 + 2*h)
    return 2*h / (1 + root)


def design(nodes, targets):
    wanted = [None if w == 1j else w/(1+w*w) for w in targets]
    gap = min(b-a for a, b in zip(nodes, nodes[1:]))
    width = min(gap, nodes[0]) / (3 + 10*len(nodes))
    bands = [(s, width, max(0.0, c.imag)/math.pi)
             for s, c in zip(nodes, wanted) if c is not None]
    fixed_atoms = [(s, width/10) for s, c in zip(nodes, wanted) if c is None]
    finite = [(s, c) for s, c in zip(nodes, wanted) if c is not None]

    def initial(s):
        return (sum(triangle(*band, s) for band in bands)
                + sum(mass/(t-s) for t, mass in fixed_atoms))

    b = [c.real-initial(s).real for s, c in finite]
    x = b.copy()
    for _ in range(30):
        atoms = [(s+math.copysign(width, v), width*abs(v))
                 for (s, _), v in zip(finite, x)]
        x = [v - sum(mass/(t-s) for j, (t, mass) in enumerate(atoms) if j != i)
             for i, ((s, _), v) in enumerate(zip(finite, b))]
    atoms = fixed_atoms + [(s+math.copysign(width, v), width*abs(v))
                           for (s, _), v in zip(finite, x) if v != 0]

    def h(s):
        if any(s == t for t, _ in atoms):
            return None
        return (sum(triangle(*band, s) for band in bands)
                + sum(mass/(t-s) for t, mass in atoms))

    return h


def response(h, z):
    s = z*z
    if s.imag < 0:
        return half_disk(h(s.conjugate())).conjugate()
    return half_disk(h(s))


def main():
    nodes = (1.0, 1.3, 1.9, 2.4, 3.8, 4.4)
    targets = (-1+0j, 1+0j, 1j, 0.6+0.8j, -0.35+0.2j, 0.2+0j)
    h = design(nodes, targets)
    assert 0 < h(0).real < 0.5 and abs(h(0).imag) < 1e-14
    residual = max(abs(half_disk(h(s))-w) for s, w in zip(nodes, targets))
    # The two corners have a square-root modulus of continuity.
    assert residual < 5e-7
    boundary = [half_disk(h(j / 2000)) for j in range(12001)]
    assert max(map(abs, boundary)) < 1 + 1e-13
    assert min(w.imag for w in boundary) > -1e-13
    for a in range(-40, 41):
        for b in (0.001, 0.03, 0.2, 1.0):
            z = complex(a/15, b)
            w = response(h, z)
            assert (z*w).imag >= -1e-12
            assert abs(response(h, -z.conjugate()) - w.conjugate()) < 1e-12
    print("6 material samples verified, including +1, -1, i and the round rim")
    print("maximum target residual < 5e-7 (square-root corners included)")
    print("12001 real-axis samples in the prescribed closed material cap")
    print("324 upper-plane samples pass electromagnetic passivity and reality")
    print(f"h(0) = {h(0).real:.8f} < 1/2")


if __name__ == "__main__":
    main()
