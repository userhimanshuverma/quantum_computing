# day-16/shor.py
# Shor's algorithm — classical wrapper + quantum period finding intuition

import numpy as np
from math import gcd
from fractions import Fraction

def classical_period_finding(a, N):
    """Find smallest r such that a^r ≡ 1 (mod N)."""
    r, value = 1, a % N
    while value != 1:
        value = (value * a) % N
        r += 1
        if r > N: return None
    return r

def shor_factor(N, a):
    """
    Factor N using Shor's algorithm (classical period finding for demo).
    Returns (factor1, factor2) or (None, None).
    """
    print(f"\nFactoring N={N} with a={a}")
    
    common = gcd(a, N)
    if common > 1:
        print(f"  Lucky: gcd({a},{N})={common}")
        return common, N // common
    
    r = classical_period_finding(a, N)
    print(f"  Period r={r}")
    
    if r is None or r % 2 != 0:
        print("  Period odd or not found — try different a")
        return None, None
    
    x = pow(a, r // 2, N)
    if x == N - 1:
        print("  a^(r/2) ≡ -1 (mod N) — try different a")
        return None, None
    
    f1, f2 = gcd(x - 1, N), gcd(x + 1, N)
    
    for f in [f1, f2]:
        if 1 < f < N:
            print(f"  ✓ {N} = {f} × {N//f}")
            return f, N // f
    
    return None, None

def show_period_table(a, N):
    """Show the periodic function f(x) = a^x mod N."""
    print(f"\nf(x) = {a}^x mod {N}:")
    for x in range(min(N + 1, 25)):
        val = pow(a, x, N)
        marker = " ← period!" if x > 0 and val == 1 else ""
        print(f"  f({x:2d}) = {val:3d}{marker}")
        if x > 0 and val == 1:
            break

if __name__ == "__main__":
    print("=== Shor's Algorithm Demo ===\n")
    
    test_cases = [(15, 7), (15, 2), (21, 4), (35, 3)]
    for N, a in test_cases:
        show_period_table(a, N)
        shor_factor(N, a)
    
    print("\n=== RSA Threat Summary ===")
    print("RSA-2048: classical GNFS ≈ exp(O(n^(1/3)·(log n)^(2/3))), Shor's ≈ O(n³)")
    print("Requires ~4000 logical qubits (millions physical) — not yet available")
    print("Post-quantum standards (CRYSTALS-Kyber etc.) being deployed now")
