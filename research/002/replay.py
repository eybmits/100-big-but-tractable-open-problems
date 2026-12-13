"""Independent check of least shifts. Usage: python3 replay.py records/*.txt"""
from array import array
from math import gcd, isqrt
from pathlib import Path
import sys

BRIDGE = 8_803_369


def prime_table(limit):
    marked = bytearray(limit + 1)
    for i in range(2, isqrt(limit) + 1):
        if not marked[i]:
            marked[i*i::i] = bytes([1]) * ((limit - i*i)//i + 1)
    return array("I", (i for i in range(2, limit+1) if not marked[i]))


def factor(n, primes):
    for r in primes:
        if r*r > n:
            break
        if n % r == 0:
            power = 0
            while n % r == 0:
                n //= r
                power += 1
            yield r, power
    if n > 1:
        yield n, 1


def split(p, x, primes):
    # For c/(p*x), enumerate all divisors of (p*x)^2 using p prime and x < p.
    assert 0 < x < p
    c, t = 4*x-p, p*x
    assert c > 0 and gcd(c, t) == 1
    ds = [1]
    for r, k in factor(x, primes):
        ds = [d*r**e for e in range(2*k+1) for d in ds]
    for a in ds:
        for d in (a, a*p, a*p*p):
            if (t + d) % c == 0:
                y = (t + d) // c
                z = (t + t*t//d) // c
                assert min(y, z) > 0
                assert 4*x*y*z == p*(y*z + x*z + x*y)
                return (x, *sorted((y, z)))
    return None


def first(p, upper, primes):
    if p == 2:
        return 2, (1, 2, 2)
    for x in range(p//4+1, (p+upper)//4+1):
        result = split(p, x, primes)
        if result is not None:
            return 4*x-p, result
    raise AssertionError(f"No solution for {p} through {upper}")


def main():
    intervals = []
    for path in sys.argv[1:]:
        rows = [s.split() for s in Path(path).read_text().splitlines() if s]
        lo, hi, cut = next((int(r[1]), int(r[2]), int(r[4])) for r in rows if r[0] == "interval")
        count = next(int(r[-1]) for r in rows if r[0] == "bases")
        hits = sorted((int(r[1]), int(r[3])) for r in rows if r[0] == "p")
        assert len(hits) == count and len(set(p for p, _ in hits)) == count
        intervals.append((lo, hi, cut, hits))

    primes = prime_table(max([BRIDGE] + [isqrt(b) for _, b, _, _ in intervals]))
    record = 0
    for p in primes:
        if p > BRIDGE:
            break
        shift, solution = first(p, 255, primes)
        if shift > record:
            record = shift
            print(p, shift, *solution)

    # These checks verify every reported hit, not the completeness of the C++ scan.
    # An interval with cutoff above the current record needs a separate bridge check.
    end = BRIDGE
    for lo, hi, cut, hits in sorted(intervals):
        assert lo <= end+1 <= hi and cut <= record
        end = hi
        for p, c in hits:
            assert lo <= p <= hi and p % 24 == 1 and c > cut
            assert list(factor(p, primes)) == [(p, 1)]
            shift, solution = first(p, c, primes)
            assert shift == c
            if shift > record:
                record = shift
                print(p, shift, *solution)
        print("checked", len(hits), "listed primes in", lo, hi)


if __name__ == "__main__":
    main()
