"""One-dimensional Maxwell two-ports, exact-case certificates and dispersion. Stdlib."""
import cmath
from fractions import Fraction
from math import asin, atan, cos, exp, floor, pi, sin, sqrt, tan

NMAX = 2
IDENTITY = ((1,0),(0,1))
LEFT = ((1,1),(1j/NMAX,-1j/NMAX))
LEFT_INV = ((0.5,-0.5j*NMAX),(0.5,0.5j*NMAX))


def product(a,b):
    return tuple(tuple(sum(a[i][l]*b[l][j] for l in range(2))
                       for j in range(2)) for i in range(2))


def layer(k,n,length):
    phase=k*n*length
    return ((cos(phase),NMAX/n*sin(phase)),(-n/NMAX*sin(phase),cos(phase)))


def transfer(k,stack):
    out=IDENTITY
    for length,n in stack:
        out=product(layer(k,n,length),out)
    return out


def scattering(u):
    m=product(LEFT_INV,product(u,LEFT))
    t=1/m[1][1]
    return ((-m[1][0]*t,t),(t,m[0][1]*t))


def discrepancy(a,b):
    return max(abs(a[i][j]-b[i][j]) for i in range(2) for j in range(2))


def target(sign):
    return ((-0.6,sign*0.8j),(sign*0.8j,-0.6))


def inverse_monotone(fun,low,high,tolerance=1e-13):
    assert fun(low)<=0<=fun(high)
    while high-low>tolerance:
        mid=(low+high)/2
        if fun(mid)<=0:
            low=mid
        else:
            high=mid
    return low


def semicircle(u,h):
    """Boundary value from above in squared frequency, including both band edges."""
    t=1+(1-u)/h
    if t >= 1:
        return 1/(t+sqrt(t*t-1))
    if t <= -1:
        return 1/(t-sqrt(t*t-1))
    return t+1j*sqrt(1-t*t)


def dielectric(a,b,u):
    background=2.5
    if a==b:
        return a
    r=(a-background)/(b-background)
    assert 0<r<1
    return background+(b-background)*semicircle(u,2*r/(1-r)**2)


def main():
    k1,k2=1,Fraction(7,5)
    first,second,shared=Fraction(1,4),Fraction(15,28),Fraction(5,4)
    assert Fraction(1,2)<second<shared and shared/second==Fraction(7,3)
    print("Exact thicknesses divided by pi: L1=1/4, L2=15/28, L_joint=5/4; ratio=7/3")
    for k,single,sign in ((k1,first,1),(k2,second,-1)):
        for length in (single,shared):
            mode=scattering(transfer(k,[(pi*float(length),2)]))
            assert discrepancy(mode,target(sign))<2e-14
    sigma=0.001
    vector_error=sqrt(1+1/NMAX**2)*(1.5+3/(0.8-sigma))*sigma
    eta=asin(vector_error)
    first_upper=pi/2+atan(tan(eta)/2)
    second_lower=(1.5*pi-eta)/(float(k2)*NMAX)
    joint_lower=(2.5*pi-eta)/NMAX
    assert first_upper<second_lower and joint_lower>pi*float(second)
    print(f"Lossless tolerance |delta S_ij|<={sigma}: first-window end {first_upper:.8f}, second-window start {second_lower:.8f}, L_joint >= {floor(joint_lower*10**8)/10**8:.8f}")
    for m in (1,10,100,1000,10000):
        ratio=Fraction(4*m+3,4*m+1)
        frequency=float(ratio)
        dk=2/(4*m+1)
        alpha=frequency*(NMAX-1/NMAX)/2
        witness=(4*m+1)*pi/(2*NMAX)
        bound=inverse_monotone(lambda length:NMAX*dk*length*exp(alpha*length)-2,0,min(witness,100))
        err=max(discrepancy(scattering(transfer(k,[(witness,2)])),target(sign))
                for k,sign in ((k1,1),(frequency,-1)))
        assert err<1e-10
        print(f"nondispersive m={m:5d}, k2/k1={ratio}, separation bound L>={floor(bound*10**8)/10**8:.8f}, witness L={witness:.6f}")
    # Causal dispersion with uniform global contrast. Five full turns in each pad.
    length=(Fraction(1,4)+Fraction(50,9))*pi
    for r in (1.001,1.01,1.04,1.08):
        d1,d2=pi/4,3*pi/(4*r)
        n1=10*pi/(length-d1)
        n2=10*pi/(r*(length-d2))
        assert sqrt(2.5)<n1<n2<=2
        materials=((d1,4,4),(d2-d1,n1*n1,4),(length-d2,n1*n1,n2*n2))
        errs=[]
        for u,k,sign in ((0,1,1),(1,r,-1)):
            stack=[(ell,cmath.sqrt(dielectric(a,b,u)).real) for ell,a,b in materials]
            errs.append(discrepancy(scattering(transfer(k,stack)),target(sign)))
        for _,a,b in materials:
            for u in (-1e6,-100,-1,0,0.5,1,1.1,2,10,100,1e6):
                eps=dielectric(a,b,u)
                assert eps.real>=1-1e-12 and abs(eps)<=4+1e-12
        assert max(errs)<1e-12
        print(f"bounded causal profiles k2/k1={r:.3f}: pad indices {n1:.8f}, {n2:.8f}, common L={length:.8f}, two-port residual {max(errs):.2e}")


if __name__=="__main__":
    main()
