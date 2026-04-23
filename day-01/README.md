# Day 1 — Classical vs Quantum Computing

## What We're Covering Today

Before we can understand quantum computing, we need to be crystal clear about what classical computing is — and where it hits a wall. Today is about building the right mental model so that quantum ideas make sense when we introduce them.

---

## 1. How Classical Computers Work

Every classical computer — your laptop, your phone, a supercomputer — operates on the same fundamental principle: it processes information as **bits**.

A bit is the simplest possible unit of information. It has exactly two states:
- `0` (off, false, no voltage)
- `1` (on, true, voltage present)

Everything your computer does — running apps, playing video, sending messages — is ultimately billions of bits being flipped and combined according to logical rules.

### Logic Gates

Classical computers manipulate bits using **logic gates**. These are simple operations:

```
NOT gate:   NOT 0 = 1,   NOT 1 = 0
AND gate:   1 AND 1 = 1, 1 AND 0 = 0
OR gate:    1 OR 0 = 1,  0 OR 0 = 0
```

By combining millions of these gates, you can build anything — from a calculator to an operating system.

### The Key Point

At any moment, a classical bit is in exactly one state: 0 or 1. Not both. Not somewhere in between. This seems obvious, but it's the crucial limitation we'll be challenging.

---

## 2. Where Classical Computers Struggle

Classical computers are extraordinarily powerful. But there are specific types of problems where they hit a fundamental wall — not because of engineering limitations, but because of the nature of the problem itself.

### The Exponential Explosion Problem

Consider this: you want to find the best route visiting 10 cities. There are about 3.6 million possible routes. A computer can check those quickly.

Now try 50 cities. There are more possible routes than atoms in the observable universe. Even the fastest classical supercomputer would take longer than the age of the universe to check them all.

This is called **combinatorial explosion** — the number of possibilities grows exponentially with the problem size.

### Other Hard Problems

- **Factoring large numbers**: Given a 2048-bit number, find its prime factors. Classical computers have no efficient algorithm for this. (This is the basis of RSA encryption.)
- **Simulating molecules**: To simulate how a molecule behaves, you need to track the quantum state of every electron. For a molecule with 50 electrons, this requires more memory than exists on Earth.
- **Optimization**: Finding the global optimum in a massive search space (logistics, drug design, financial modeling).

These aren't problems we'll solve by building faster classical chips. They require a fundamentally different approach.

---

## 3. The Quantum Idea

Quantum computing doesn't just make classical computing faster. It uses the laws of quantum mechanics to process information in a completely different way.

The key ideas (we'll explore each deeply in coming days):

**Superposition**: A quantum bit (qubit) can be in a combination of 0 and 1 simultaneously — not randomly switching between them, but genuinely existing in both states at once until measured.

**Entanglement**: Two qubits can be correlated in a way that has no classical equivalent. Measuring one instantly tells you something about the other, regardless of distance.

**Interference**: Quantum states can interfere with each other — like waves. We can engineer this interference to amplify correct answers and cancel wrong ones.

These three properties, working together, allow quantum algorithms to explore many possibilities simultaneously and extract useful answers efficiently.

---

## 4. What Quantum Computing Is NOT

This is important. There's a lot of hype around quantum computing, and some of it is misleading.

**Quantum computers are NOT:**
- Faster classical computers (they use a completely different model)
- Able to solve all problems faster (only specific problem types benefit)
- Currently practical for most real-world tasks (we're in early days)
- Magic — they follow strict physical laws

**Quantum computers ARE:**
- Genuinely better for specific problem classes (factoring, simulation, search)
- A new computational paradigm worth understanding
- Actively being developed by major companies and governments
- Likely to be transformative for specific industries within 10–20 years

---

## 5. Classical vs Quantum — Side by Side

| Property | Classical Computer | Quantum Computer |
|---|---|---|
| Basic unit | Bit (0 or 1) | Qubit (superposition of 0 and 1) |
| State at any time | Definite (0 or 1) | Probabilistic until measured |
| Operations | Logic gates (AND, OR, NOT) | Quantum gates (unitary matrices) |
| Parallelism | Explicit (multiple cores) | Implicit (superposition) |
| Error rate | Extremely low | Currently high (NISQ era) |
| Best for | General computation | Specific hard problems |
| Scalability | Billions of transistors | Tens to hundreds of qubits (today) |

---

## 6. A Concrete Analogy

Imagine you're searching for a specific book in a library with a million books, but the books aren't organized.

**Classical approach**: Check each book one by one. On average, you'll find it after checking 500,000 books.

**Quantum approach (Grover's algorithm)**: Using superposition and interference, you can find the book in roughly 1,000 steps — a quadratic speedup.

This isn't magic. It's a carefully engineered use of quantum interference to amplify the probability of finding the right answer. We'll build this algorithm on Day 14.

---

## Key Takeaways

- Classical computers process bits — definite 0s and 1s — using logic gates
- Some problems are exponentially hard for classical computers by nature, not engineering
- Quantum computers use qubits, superposition, entanglement, and interference
- Quantum computing is not universally faster — it excels at specific problem types
- We're in the NISQ era: real quantum hardware exists but is noisy and limited
- The goal is to understand the principles deeply, not just the buzzwords

---

## Code: Simulating Classical Logic in Python

Before we touch quantum code, let's be explicit about what we're leaving behind.

```python
# day-01/classical_logic.py
# Simulating classical logic gates in Python
# This is what classical computers do at their core

# ─── Basic Logic Gates ───────────────────────────────────────────────────────

def NOT(bit):
    """Flip a bit: 0 → 1, 1 → 0"""
    return 1 - bit

def AND(bit_a, bit_b):
    """Return 1 only if both inputs are 1"""
    return 1 if (bit_a == 1 and bit_b == 1) else 0

def OR(bit_a, bit_b):
    """Return 1 if at least one input is 1"""
    return 1 if (bit_a == 1 or bit_b == 1) else 0

def XOR(bit_a, bit_b):
    """Return 1 if inputs differ"""
    return 1 if bit_a != bit_b else 0

# ─── Demonstrate the Exponential Problem ─────────────────────────────────────

import itertools
import time

def brute_force_search(n_bits, target):
    """
    Search through all 2^n combinations of n bits to find a target.
    This demonstrates why classical search is slow for large inputs.
    """
    total_combinations = 2 ** n_bits
    print(f"\nSearching through {total_combinations:,} combinations of {n_bits} bits...")
    
    start = time.time()
    for i, combo in enumerate(itertools.product([0, 1], repeat=n_bits)):
        if combo == target:
            elapsed = time.time() - start
            print(f"Found target at position {i+1} of {total_combinations:,}")
            print(f"Time: {elapsed:.4f} seconds")
            return combo
    return None

# ─── Main Demo ────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("=== Classical Logic Gates ===")
    print(f"NOT(0) = {NOT(0)}")
    print(f"NOT(1) = {NOT(1)}")
    print(f"AND(1, 1) = {AND(1, 1)}")
    print(f"AND(1, 0) = {AND(1, 0)}")
    print(f"OR(0, 1) = {OR(0, 1)}")
    print(f"OR(0, 0) = {OR(0, 0)}")
    print(f"XOR(1, 0) = {XOR(1, 0)}")
    print(f"XOR(1, 1) = {XOR(1, 1)}")

    print("\n=== Exponential Search Demo ===")
    # Search for a specific 20-bit pattern
    # 2^20 = 1,048,576 combinations
    target = tuple([1, 0, 1, 1, 0, 0, 1, 0, 1, 1, 0, 1, 0, 0, 1, 1, 0, 1, 0, 1])
    brute_force_search(20, target)

    print("\n=== Why This Matters ===")
    for n in [10, 20, 30, 50, 100, 256]:
        combinations = 2 ** n
        print(f"  {n:3d} bits → {combinations:.2e} combinations")
    
    print("\nFor 256 bits (RSA key size), a classical computer would need")
    print("more time than the age of the universe to brute-force search.")
    print("Quantum algorithms can do this exponentially faster.")
```

**To run:**
```bash
python day-01/classical_logic.py
```

---

## Summary

Today we established the foundation: classical computers are powerful but face fundamental limits on certain problem types. Quantum computing offers a different computational model — not a faster classical computer, but a new kind of machine that exploits quantum mechanical phenomena. Tomorrow, we'll meet the qubit — the quantum equivalent of a bit — and start to understand what makes it genuinely different.
