"""Finite-frequency passive spatial channel interpolation, standard library."""

import cmath
from fractions import Fraction
import math


NODES = (1+0j, 1j, -1j)
root = 1+1j+cmath.sqrt(-1+2j)
assert abs(root) > 1


def outer(z):
    # For nodes (1,i,-i), sum |ell_j|² = 4*((cos(theta)-1)**2+1).
    # Its exterior roots are root and root.conjugate(). Normalize at z=1.
    value = (1-z/root)*(1-z/root.conjugate())
    reference = (1-1/root)*(1-1/root.conjugate())
    return 2*value/reference


def cardinal(j,z):
    def b(value):
        return math.prod(value-t for k,t in enumerate(NODES) if k!=j)/outer(value)
    return (b(z)/b(NODES[j]))**2


def conj(matrix):
    return [[v.conjugate() for v in row] for row in matrix]


def mult(x,y):
    return [[sum(v*w for v,w in zip(row,col)) for col in zip(*y)] for row in x]


def matrix_norm(x):
    """Spectral norm of a matrix with two rows from the Hermitian Gram matrix."""
    a,b = [sum(abs(v)**2 for v in row) for row in x]
    c = sum(v*w.conjugate() for v,w in zip(*x))
    return math.sqrt((a+b+math.sqrt((a-b)**2+4*abs(c)**2))/2)


def interpolate(z, data):
    return [[sum(cardinal(j,z)*m[a][b] for j,m in enumerate(data))
             for b in range(len(data[0][0]))] for a in range(len(data[0]))]


def distance(x,y):
    return matrix_norm([[u-v for u,v in zip(row,col)] for row,col in zip(x,y)])


def run():
    k=math.sqrt(.6)
    u=2**-.5
    def paired(first, second):
        return [first,second,conj(second)]
    tx=paired([[1,0,0],[0,0,0]],[[0,u,1j*u],[k,0,0]])
    rx=paired([[1,0],[0,0]],[[u,1j*u*k],[1j*u,u*k]])
    target=[mult(y,x) for x,y in zip(tx,rx)]
    assert matrix_norm(target[0])==1
    assert abs(matrix_norm(target[1])-1)<2e-15
    cardinal_error=max(abs(cardinal(j,t)-int(j==m))
                       for j in range(3) for m,t in enumerate(NODES))
    sample_error=max(distance(mult(interpolate(z,rx),interpolate(z,tx)),t)
                     for z,t in zip(NODES,target))
    power_error=0.
    norms=[0.,0.,0.]
    symmetry_error=0.
    peak_gap=1.
    for i in range(4001):
        angle=2*math.pi*i/4001
        z=cmath.exp(1j*angle)
        power_error=max(power_error,abs(sum(abs(cardinal(j,z)) for j in range(3))-1))
        x,y=interpolate(z,tx),interpolate(z,rx)
        vals=[matrix_norm(x),matrix_norm(y),matrix_norm(mult(y,x))]
        norms=[max(a,b) for a,b in zip(norms,vals)]
        symmetry_error=max(symmetry_error,distance(interpolate(z.conjugate(),rx),conj(y)))
        if min(abs(z-t) for t in NODES)>.15:
            h=sum((t+z)/(t-z) for t in NODES)
            peak_gap=min(peak_gap,1-abs(h/(1+h)))
    assert sample_error<1e-14 and cardinal_error<1e-14
    assert power_error<1e-13 and max(norms)<1+1e-13
    assert symmetry_error<1e-13 and peak_gap>0.
    # An exactly contractive triangular full map saturating the geometric slack.
    # I - M^T M must have zero determinant and a positive first diagonal element.
    a,d=Fraction(3,5),Fraction(4,5)
    e,f=Fraction(4,5),Fraction(3,5)
    c=e*f
    slack11,slack22=1-a*a-c*c,1-d*d
    assert slack11>0 and slack11*slack22==(c*d)**2
    print("Ranks at 1,i,-i: 1,2,2; two directed cut channels.")
    print(f"Exterior scalar factor roots have modulus {abs(root):.8f}.")
    print(f"Cardinal error {cardinal_error:.2e}; sample transfer error {sample_error:.2e}.")
    print(f"4001 frequency checks: max partition error {power_error:.2e}; "
          f"largest TX, RX, cascade norms {norms[0]:.10f}, {norms[1]:.10f}, {norms[2]:.10f}.")
    print(f"Reality residual {symmetry_error:.2e}; smallest strict peak margin on "
          f"grid away from nodes {peak_gap:.6f}.")
    print(f"Exact block-triangular test: A={a}, D={d}, C={c}, determinant of slack zero.")
    print("PASS")


if __name__=="__main__":
    run()
