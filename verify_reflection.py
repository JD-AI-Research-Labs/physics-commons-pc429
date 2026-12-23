"""Reproduce the fixed-reference, phase-insensitive reflection bound."""

import cmath
import math


def slab_reflection(index, k, length):
    interface = (1 - index) / (1 + index)
    phase = cmath.exp(2j * index * k * length)
    return interface * (1 - phase) / (1 - interface**2 * phase)


def lower_bound(k1, k2):
    def upper_variation(length):
        return 4 * (k2 - k1) * length * math.exp(1.5 * k2 * length)

    lo, hi = 0.0, 1.0
    while upper_variation(hi) < 0.75:
        hi *= 2
    for _ in range(60):
        mid = (lo + hi) / 2
        if upper_variation(mid) < 0.75:
            lo = mid
        else:
            hi = mid
    return lo


def main():
    k1 = 1.0
    individual = math.pi / 4
    assert abs(slab_reflection(2, k1, individual) + 0.6) < 1e-14
    assert slab_reflection(1, k1, individual) == 0
    print(f"individual maximum is at most pi/4 (approximately {individual:.9f})")
    for m in (10, 100, 1000):
        k2 = k1 * (2 * m + 2) / (2 * m + 1)
        shared = (2 * m + 1) * math.pi / 4
        bound = lower_bound(k1, k2)
        assert abs(slab_reflection(2, k1, shared) + 0.6) < 1e-10
        assert abs(slab_reflection(2, k2, shared)) < 1e-10
        assert individual < bound < shared
        print(f"m={m:4d}, common lower bound={math.floor(bound*10**9)/10**9:.9f}, "
              f"feasible thickness={(2*m+1)}*pi/4 (approximately {shared:.9f})")


if __name__ == "__main__":
    main()
