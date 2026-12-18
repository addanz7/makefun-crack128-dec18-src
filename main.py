import os
from math import gcd, isqrt

# Primes below 1000 (sieve) and their product. One gcd against the
# primorial finds every small factor in a single C call, which is far
# cheaper than trial-dividing by each prime in Python.
_sieve = bytearray(b"\x01") * 1000
_sieve[0] = _sieve[1] = 0
for _i in range(2, 32):
    if _sieve[_i]:
        _sieve[_i * _i : 1000 : _i] = b"\x00" * len(_sieve[_i * _i : 1000 : _i])
PRIMES = [i for i in range(1000) if _sieve[i]]
PRIMORIAL = 1
for _p in PRIMES:
    PRIMORIAL *= _p

# Bases that decide primality for every n < 2^64.
BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n):
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in BASES:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def brent(n):
    # Pollard's rho with Brent's cycle search and batched gcd.
    # Retries with the next polynomial constant if a run collapses.
    c = 1
    while True:
        y = 2
        g = 1
        r = 1
        q = 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r:
                ys = y
                lim = r - k
                if lim > 256:
                    lim = 256
                for _ in range(lim):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                if g != 1:
                    break
                k += 256
            r <<= 1
        if g == n:
            while True:
                ys = (ys * ys + c) % n
                g = gcd(abs(x - ys), n)
                if g > 1:
                    break
        if g != n:
            return g
        c += 1


def factor(x):
    out = []
    g = gcd(x, PRIMORIAL)
    if g > 1:
        for p in PRIMES:
            if g % p == 0:
                while x % p == 0:
                    out.append(p)
                    x //= p
                g //= p
                if g == 1:
                    break
    stack = [x] if x > 1 else []
    while stack:
        n = stack.pop()
        if is_prime(n):
            out.append(n)
            continue
        r = isqrt(n)
        if r * r == n:
            stack.append(r)
            stack.append(r)
            continue
        d = brent(n)
        stack.append(d)
        stack.append(n // d)
    out.sort()
    return out


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        nums = list(map(int, f.read().split()))
    cache = {}
    lines = []
    for x in nums[1 : 1 + nums[0]]:
        line = cache.get(x)
        if line is None:
            line = " ".join(map(str, factor(x)))
            cache[x] = line
        lines.append(line)
    with open(os.path.join(out_dir, name[:-2] + "out"), "w") as f:
        f.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
