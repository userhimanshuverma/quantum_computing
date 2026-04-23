# Day 16 — Shor's Algorithm (Intuitive)

## What We're Covering Today

Shor's algorithm is the most famous quantum algorithm. It factors large integers exponentially faster than any known classical algorithm. This threatens RSA encryption — the backbone of internet security. Today we understand how it works intuitively, and implement a small version.

---

## 1. Why Factoring Matters

RSA encryption (used in HTTPS, banking, email) relies on the fact that multiplying two large primes is easy, but factoring the result is hard:

```
Easy:    p × q = N    (milliseconds)
Hard:    N → p, q     (millions of years for 2048-bit N, classically)
```

The best classical factoring algorithm (General Number Field Sieve) runs in sub-exponential time: roughly `exp(O(n^(1/3) · (log n)^(2/3)))` where n is the number of bits. For a 2048-bit number, this is completely infeasible in practice.

Shor's algorithm runs in polynomial time: O(n² log n · log log n), often simplified to O(n³). For the same 2048-bit number, a sufficiently large quantum computer could factor it in hours.

---

## 2. The Mathematical Reduction

Shor's key insight: **factoring reduces to period finding**.

Given N to factor:
1. Pick a random number a < N (with gcd(a, N) = 1)
2. Find the period r of the function f(x) = aˣ mod N
   - f is periodic: f(x + r) = f(x) for all x
3. If r is even and a^(r/2) ≢ -1 (mod N), then:
   - gcd(a^(r/2) - 1, N) and gcd(a^(r/2) + 1, N) are non-trivial factors of N

**Example**: Factor N = 15, choose a = 7
```
7¹ mod 15 = 7
7² mod 15 = 4
7³ mod 15 = 13
7⁴ mod 15 = 1   ← period r = 4
7⁵ mod 15 = 7   ← repeats

r = 4 (even ✓)
7^(4/2) = 7² = 49
49 mod 15 = 4 ≠ 14 (≠ -1 mod 15) ✓

gcd(49 - 1, 15) = gcd(48, 15) = 3  ← factor!
gcd(49 + 1, 15) = gcd(50, 15) = 5  ← factor!
15 = 3 × 5 ✓
```

---

## 3. The Quantum Part: Period Finding

The classical part (steps 1 and 3) is easy. The hard part is step 2: finding the period r.

Classically, finding the period of f(x) = aˣ mod N by brute force requires O(N) evaluations — you just compute f(0), f(1), f(2), ... until you see a repeat. Since r divides φ(N) ≤ N, you find the period in at most N steps. There are faster classical methods (baby-step giant-step runs in O(√N)), but none are polynomial in the number of bits n = log₂N.

Quantum period finding uses:
1. **Superposition**: Evaluate f on all inputs simultaneously
2. **QFT**: Transform the periodic state to reveal the period

### The Quantum Circuit (High Level)

```
|0⟩^n ──[H⊗n]──[Uf]──[QFT†]──[Measure]──
|0⟩^m ──────────────────────────────────
```

Where:
- n qubits: input register (superposition of all x values)
- m qubits: output register (stores f(x) = aˣ mod N)
- Uf: quantum oracle computing f(x) = aˣ mod N
- QFT†: inverse QFT to extract period information

### Why It Works

After applying Uf to the superposition:
```
(1/√2^n) Σₓ |x⟩|aˣ mod N⟩
```

Measuring the output register collapses the input to a superposition of all x values that give the same f(x). This creates a periodic state in the input register.

The QFT of a periodic state concentrates amplitude at multiples of 2^n/r. Measuring gives k·2^n/r for some k, and continued fractions gives us r.

---

## 4. Practical Limitations

A quantum computer that could break RSA-2048 would need:
- ~4000 logical qubits
- Millions of physical qubits (due to error correction overhead)
- Current best: ~1000 noisy physical qubits

We're not there yet. But the algorithm is real, and the threat is taken seriously — which is why NIST has been standardizing post-quantum cryptography algorithms.

---

## Key Takeaways

- Shor's algorithm factors N in O(n³) time — exponential speedup over classical
- It reduces factoring to period finding via number theory
- The quantum part uses superposition + QFT to find the period efficiently
- This threatens RSA encryption — motivating post-quantum cryptography
- Practical implementation requires thousands of error-corrected qubits (not yet available)

---

## Code: Shor's Algorithm (Small Example)

```python
# day-16/shor.py
# Shor's algorithm for small numbers

import numpy as np
from math import gcd
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.quantum_info import Statevector
from fractions import Fraction

simulator = AerSimulator()

def classical_period_finding(a, N):
    """
    Classical period finding for small N.
    Find smallest r such that a^r ≡ 1 (mod N).
    """
    r = 1
    value = a % N
    while value != 1:
        value = (value * a) % N
        r += 1
        if r > N:
            return None  # No period found
    return r

def shor_classical_steps(N, a=None):
    """
    Demonstrate Shor's algorithm using classical period finding.
    (The quantum part is the period finding — we show the classical wrapper.)
    """
    print(f"=== Factoring N={N} ===\n")
    
    if a is None:
        # Try different values of a
        import random
        candidates = list(range(2, N))
        random.shuffle(candidates)
        a = candidates[0]
    
    print(f"Step 1: Choose random a={a}")
    
    # Check if we got lucky
    common = gcd(a, N)
    if common > 1:
        print(f"Lucky! gcd({a}, {N}) = {common} is already a factor!")
        return common, N // common
    
    print(f"Step 2: Find period of f(x) = {a}^x mod {N}")
    
    # Show the function values
    print(f"\nf(x) = {a}^x mod {N}:")
    for x in range(min(20, N)):
        val = pow(a, x, N)
        print(f"  f({x}) = {val}", end="")
        if x > 0 and val == 1:
            print(f"  ← period r={x}")
            break
        print()
    
    r = classical_period_finding(a, N)
    print(f"\nPeriod r = {r}")
    
    if r is None or r % 2 != 0:
        print("Period is odd or not found — try different a")
        return None, None
    
    # Step 3: Compute factors
    x = pow(a, r // 2, N)
    print(f"\nStep 3: a^(r/2) mod N = {a}^{r//2} mod {N} = {x}")
    
    if x == N - 1:
        print("a^(r/2) ≡ -1 (mod N) — try different a")
        return None, None
    
    factor1 = gcd(x - 1, N)
    factor2 = gcd(x + 1, N)
    
    print(f"\ngcd({x}-1, {N}) = gcd({x-1}, {N}) = {factor1}")
    print(f"gcd({x}+1, {N}) = gcd({x+1}, {N}) = {factor2}")
    
    if factor1 > 1 and factor1 < N:
        print(f"\n✓ Found factors: {N} = {factor1} × {N//factor1}")
        return factor1, N // factor1
    elif factor2 > 1 and factor2 < N:
        print(f"\n✓ Found factors: {N} = {factor2} × {N//factor2}")
        return factor2, N // factor2
    else:
        print("Factors not found — try different a")
        return None, None

def quantum_period_finding_small(a, N):
    """
    Quantum period finding for very small N using Qiskit.
    This is a simplified version that works for N=15.
    """
    print(f"\n=== Quantum Period Finding: a={a}, N={N} ===\n")
    
    # For N=15, we need 4 qubits for the output register
    # and 8 qubits for the input register (2^8 = 256 >> 15)
    n_count = 8   # counting register
    n_target = 4  # target register (log2(N) bits)
    
    qc = QuantumCircuit(n_count + n_target, n_count)
    
    # Initialize target register to |1⟩
    qc.x(n_count)
    
    # Superposition on counting register
    for i in range(n_count):
        qc.h(i)
    
    # Apply controlled-U^(2^j) gates
    # U|y⟩ = |ay mod N⟩
    # For simplicity, we use a pre-computed circuit for a=7, N=15
    # In practice, this is the expensive part
    
    # This is a simplified oracle for a=7, N=15
    # (Full implementation requires modular exponentiation circuit)
    for i in range(n_count):
        power = 2**i
        # Apply a^(2^i) mod N controlled on qubit i
        # For a=7, N=15: 7^1=7, 7^2=4, 7^4=1, 7^8=1, ...
        # We approximate with phase kickback
        phase = (pow(a, power, N) * 2 * np.pi) / N
        qc.cp(phase, i, n_count)
    
    # Inverse QFT on counting register
    from day_15_qft import inverse_qft_circuit  # reuse from day 15
    # (inline the inverse QFT for self-containment)
    for j in range(n_count // 2):
        qc.swap(j, n_count - 1 - j)
    for j in range(n_count):
        for k in range(j):
            qc.cp(-np.pi / (2**(j-k)), k, j)
        qc.h(j)
    
    qc.measure(range(n_count), range(n_count))
    
    counts = simulator.run(qc, shots=1000).result().get_counts()
    
    print("Measurement results (top 5):")
    for state, count in sorted(counts.items(), key=lambda x: -x[1])[:5]:
        measured = int(state, 2)
        # Use continued fractions to find r
        frac = Fraction(measured, 2**n_count).limit_denominator(N)
        print(f"  |{state}⟩ ({measured}): {count} shots → r candidate = {frac.denominator}")
    
    return counts

def demonstrate_factoring():
    """Factor several small numbers."""
    print("=== Shor's Algorithm Demonstrations ===\n")
    
    test_cases = [
        (15, 7),
        (15, 2),
        (21, 4),
        (35, 3),
    ]
    
    for N, a in test_cases:
        print(f"\n{'='*40}")
        shor_classical_steps(N, a)

if __name__ == "__main__":
    demonstrate_factoring()
    
    print("\n\n=== Why This Threatens RSA ===\n")
    print("RSA-2048 uses N = p × q where p, q are ~1024-bit primes")
    print(f"Classical factoring: O(exp(n^(1/3))) ≈ 10^30 operations")
    print(f"Shor's algorithm:    O(n^3) ≈ {2048**3:,} operations")
    print(f"Speedup: astronomical")
    print(f"\nBut: requires ~4000 logical qubits (millions of physical qubits)")
    print(f"Current hardware: ~1000 noisy physical qubits")
    print(f"Timeline: likely 10-20 years away for RSA-2048")
    print(f"\nPost-quantum cryptography (CRYSTALS-Kyber, CRYSTALS-Dilithium)")
    print(f"is being standardized NOW to prepare for this threat.")
```

**To run:**
```bash
python day-16/shor.py
```

---

## Summary

Shor's algorithm reduces integer factoring to period finding, then uses quantum superposition and the QFT to find the period exponentially faster than classical methods. It threatens RSA encryption but requires hardware we don't yet have. The algorithm is real and the threat is taken seriously — post-quantum cryptography standards are being deployed now. Tomorrow we'll examine what "quantum advantage" actually means in practice.
