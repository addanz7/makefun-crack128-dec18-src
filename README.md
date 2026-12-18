# Crack 128 Big Numbers: Fastest Python Factorer

[![make.fun](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
![rank](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/addanz7/makefun-crack128-dec18-src/rank.svg)
![reward](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/addanz7/makefun-crack128-dec18-src/reward.svg)

Prime factorization of up to 128 integers below 2^62 in pure Python,
standard library only. Small factors come from one gcd against the
product of the primes below 1000 (a single C call instead of 168
Python trial divisions), primality is decided by the seven
Miller-Rabin bases that are exact below 2^64, perfect squares split
through `isqrt`, and the rest falls to Pollard's rho with Brent's
cycle search and batched gcd, retrying with the next polynomial
constant if a run collapses. Repeated inputs are cached.

## Run

```bash
python3 main.py
```

Reads the only file in `/input` (`<id>.in`: N, then N integers) and
writes one line of space-separated prime factors per integer, in
non-decreasing order with repeats, to `/output/<id>.out`.
