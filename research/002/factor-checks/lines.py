"""Verify the constructive common-divisor argument for nonempty boxes."""
from math import gcd
from check import data, divisors, stats


def direction(a, gamma, num, den):
    """X^2 = num / den. Use exact Euclidean remainders only."""
    r, w = 0, a
    u, v = 1, gamma
    while w*w*num > a*a*den:
        if v*v*num <= a*a*den:
            r, w = u, v
            break
        q = w//v
        r, w, u, v = u, v, r-q*u, w-q*v
    assert (gamma*r-w) % a == 0 and (r or w)
    assert r*r*den <= num and w*w*num <= a*a*den
    return r, w


def lower(v, q):
    return -((-v)//q)


def recover(key):
    m, n, A, B, C, U, V, W, H, F, G = key
    R, S = gcd(B, C), gcd(A, C)
    for a in range(U, 2*U):
        if gcd(a, A*B) != 1:
            continue
        ma = m*a
        s0, t0 = A*pow(ma, -1, R) % R, B*pow(ma, -1, S) % S
        I = [lower(f+A-ma*s0, ma*R) for f in (F, 2*F)]
        J = [lower(g+B-ma*t0, ma*S) for g in (G, 2*G)]
        if I[1] == I[0] or J[1] == J[0]:
            continue
        inv = pow(A*S, -1, a)
        gamma, kappa = -B*R*inv % a, -(B*s0+A*t0)*inv % a
        r, w = direction(a, gamma, a*F*S, G*R)
        hvals = [r*j-w*i for i in (I[0], I[1]-1) for j in (J[0], J[1]-1)]
        h0 = min(hvals)+(r*kappa-min(hvals)) % a
        seen = set()
        for h in range(h0, max(hvals)+1, a):
            D = R*r*t0-S*w*s0+R*S*h
            if D:
                stats["nonzero lines"] += 1
                for d in divisors(abs(D)):
                    if H <= d < 2*H:
                        z = A*B+C*ma*a*d
                        for f in divisors(z):
                            g = z//f
                            if (f+A) % (ma*d) == (g+B) % (ma*d) == 0:
                                seen.add(((g+B)//(ma*d), (f+A)//(ma*d), d))
            elif w*r > 0:
                stats["proportional lines"] += 1
                v = gcd(S*w, R*r)
                b, c = abs(S*w)//v, abs(R*r)//v
                d, rem = divmod(A*b+B*c+C*a, ma*b*c)
                if rem == 0:
                    seen.add((b, c, d))
        for b, c, d in seen:
            f, g = ma*c*d-A, ma*b*d-B
            if not (V <= b < 2*V and W <= c < 2*W and H <= d < 2*H
                    and F <= f < 2*F and G <= g < 2*G):
                continue
            if max(gcd(a, b), gcd(b, c), gcd(a, c), gcd(A, a*c*d),
                   gcd(B, a*b*d), gcd(C, b*c*d)) > 1:
                continue
            assert ma*b*c*d == A*b+B*c+C*a
            x, y, z = n//A*a*c*d, n//B*a*b*d, n//C*b*c*d
            assert m*x*y*z == n*(y*z+x*z+x*y)
            if x <= min(y, z):
                yield a, b, c, d, f, g


if __name__ == "__main__":
    boxes = data((m, n) for n in range(1, 97) for m in range(1, 3*n+1) if gcd(m, n) == 1)
    for key, expected in boxes.items():
        assert expected <= set(recover(key))
    print(stats)
