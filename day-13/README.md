# Day 13 — Deutsch-Jozsa Algorithm

## What We're Covering Today

The Deutsch-Jozsa algorithm is the first quantum algorithm that demonstrates a provable exponential speedup over classical computing. It's simple enough to understand completely, yet illustrates every key quantum principle: superposition, interference, and oracles.

---

## 1. The Problem

You have a black-box function (called an **oracle**) that takes an n-bit input and returns 0 or 1:

```
f: {0,1}ⁿ → {0,1}
```

You're promised that f is either:
- **Constant**: f(x) = 0 for all x, OR f(x) = 1 for all x
- **Balanced**: f(x) = 0 for exactly half the inputs, f(x) = 1 for the other half

**Question**: Is f constant or balanced?

---

## 2. Classical Complexity

To determine this classically with certainty, you need to query f at least 2^(n-1) + 1 times in the worst case.

Why? Imagine you've queried f on 2^(n-1) inputs and gotten all 0s. You still can't be certain — f could be constant-0, or it could be balanced with all the 1s hiding in the half you haven't checked yet. You need one more query to break the tie. So the worst case is 2^(n-1) + 1 queries.

For n = 100: that's 2^99 ≈ 10^30 queries. Completely infeasible.

---

## 3. Quantum Solution: 1 Query

The Deutsch-Jozsa algorithm solves this with exactly **1 oracle query**, regardless of n.

### The Circuit

```
|0⟩ⁿ ──[H⊗ⁿ]──[Oracle Uf]──[H⊗ⁿ]──[Measure]──
|1⟩  ──[H]────[         ]──
```

### Step-by-Step

**Step 1**: Start with n+1 qubits: n input qubits in |0⟩, 1 ancilla in |1⟩

**Step 2**: Apply H to all qubits:
```
Input qubits: (1/√2ⁿ) Σₓ |x⟩   (superposition of all inputs)
Ancilla: (1/√2)(|0⟩ - |1⟩) = |−⟩
```

**Step 3**: Apply oracle Uf:
```
Uf|x⟩|−⟩ = (-1)^f(x) |x⟩|−⟩
```

The oracle "kicks back" the phase (-1)^f(x) onto the input register. This is phase kickback in action.

**Step 4**: Apply H⊗ⁿ to input register again.

**Step 5**: Measure input register.

### Why It Works

After the oracle, the input register is:
```
(1/√2ⁿ) Σₓ (-1)^f(x) |x⟩
```

If f is **constant**: all phases are the same (+1 or -1). After H⊗ⁿ, all amplitude concentrates on |0...0⟩. Measuring gives |0...0⟩ with certainty.

If f is **balanced**: phases cancel out for |0...0⟩ (destructive interference). Measuring gives anything except |0...0⟩.

**Decision rule**: If you measure |0...0⟩ → constant. Otherwise → balanced.

---

## 4. The Oracle

The oracle Uf is a quantum gate that computes f without measuring:

```
Uf|x⟩|y⟩ = |x⟩|y ⊕ f(x)⟩
```

Where ⊕ is XOR. The input x is unchanged (reversibility!), and the output bit y is XORed with f(x).

For the phase kickback trick, we set y = |−⟩:
```
Uf|x⟩|−⟩ = (-1)^f(x)|x⟩|−⟩
```

---

## Key Takeaways

- Deutsch-Jozsa solves a specific problem with 1 query vs 2^(n-1)+1 classically
- It uses superposition to query all inputs simultaneously
- Phase kickback encodes f(x) as a phase on each basis state
- Interference on |0...0⟩ reveals whether f is constant or balanced
- This is the first provable exponential quantum speedup
- The problem is artificial — but the techniques are real and used in other algorithms

---

## Code: Deutsch-Jozsa Implementation

```python
# day-13/deutsch_jozsa.py
# Full implementation of the Deutsch-Jozsa algorithm

from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
import numpy as np

simulator = AerSimulator()

def constant_oracle(qc, n, value=0):
    """
    Constant oracle: f(x) = value for all x.
    If value=0: do nothing (f(x)=0 means no phase kickback).
    If value=1: apply X to ancilla (f(x)=1 means flip ancilla, causing phase kickback).
    """
    if value == 1:
        qc.x(n)   # Flip ancilla qubit (index n)

def balanced_oracle(qc, n):
    """
    Balanced oracle: f(x) = parity of x (XOR of all bits).
    This is balanced because exactly half of all n-bit strings have even parity.
    Implementation: CNOT from each input qubit to ancilla.
    """
    for i in range(n):
        qc.cx(i, n)   # CNOT from qubit i to ancilla

def deutsch_jozsa(n, oracle_type='balanced', constant_value=0):
    """
    Run the Deutsch-Jozsa algorithm.
    
    n: number of input qubits
    oracle_type: 'constant' or 'balanced'
    constant_value: 0 or 1 (only used if oracle_type='constant')
    """
    # n input qubits + 1 ancilla qubit
    qc = QuantumCircuit(n + 1, n)
    
    # Step 1: Initialize ancilla in |1⟩
    qc.x(n)
    qc.barrier()
    
    # Step 2: Apply H to all qubits
    for i in range(n + 1):
        qc.h(i)
    qc.barrier()
    
    # Step 3: Apply oracle
    if oracle_type == 'constant':
        constant_oracle(qc, n, constant_value)
    else:
        balanced_oracle(qc, n)
    qc.barrier()
    
    # Step 4: Apply H to input qubits (not ancilla)
    for i in range(n):
        qc.h(i)
    qc.barrier()
    
    # Step 5: Measure input qubits
    qc.measure(range(n), range(n))
    
    return qc

def run_and_interpret(n, oracle_type, constant_value=0):
    """Run the algorithm and interpret the result."""
    qc = deutsch_jozsa(n, oracle_type, constant_value)
    
    counts = simulator.run(qc, shots=1).result().get_counts()
    result = list(counts.keys())[0]
    
    # Decision: all zeros → constant, anything else → balanced
    is_all_zeros = all(b == '0' for b in result)
    prediction = 'constant' if is_all_zeros else 'balanced'
    correct = prediction == oracle_type
    
    return result, prediction, correct

def demonstrate_algorithm():
    print("=== Deutsch-Jozsa Algorithm ===\n")
    print("Testing with n=3 input qubits:\n")
    
    test_cases = [
        (3, 'constant', 0, "f(x) = 0 always"),
        (3, 'constant', 1, "f(x) = 1 always"),
        (3, 'balanced', 0, "f(x) = parity(x)"),
    ]
    
    for n, oracle_type, const_val, description in test_cases:
        result, prediction, correct = run_and_interpret(n, oracle_type, const_val)
        status = "✓" if correct else "✗"
        print(f"Oracle: {description}")
        print(f"  Measurement: |{result}⟩")
        print(f"  Prediction: {prediction} {status}")
        print()

def show_circuit():
    """Display the circuit for n=2."""
    print("=== Circuit for n=2 (balanced oracle) ===\n")
    qc = deutsch_jozsa(2, 'balanced')
    print(qc.draw(output='text'))
    print(f"\nDepth: {qc.depth()}")
    print(f"Oracle queries: 1 (vs {2**(2-1)+1} classically)")

def classical_comparison(n):
    """Show how many queries classical algorithm needs."""
    print(f"\n=== Classical vs Quantum for n={n} ===\n")
    
    classical_worst_case = 2**(n-1) + 1
    quantum_queries = 1
    
    print(f"Problem: Is f:{'{'}0,1{'}'}^{n} → {'{'}0,1{'}'} constant or balanced?")
    print(f"Classical worst case: {classical_worst_case:,} queries")
    print(f"Quantum (Deutsch-Jozsa): {quantum_queries} query")
    print(f"Speedup: {classical_worst_case:,}x")

if __name__ == "__main__":
    show_circuit()
    demonstrate_algorithm()
    classical_comparison(10)
    classical_comparison(50)
    
    print("\n=== Key Insight ===")
    print("The algorithm works because:")
    print("1. Superposition queries ALL inputs simultaneously")
    print("2. Phase kickback encodes f(x) as (-1)^f(x) on each state")
    print("3. Interference on |0...0⟩ reveals the global property")
    print("   - Constant: all phases same → constructive interference → |0...0⟩")
    print("   - Balanced: phases cancel → destructive interference → NOT |0...0⟩")
```

**To run:**
```bash
python day-13/deutsch_jozsa.py
```

---

## Summary

Deutsch-Jozsa is the cleanest demonstration of quantum advantage. It uses superposition to query all inputs at once, phase kickback to encode the function's output as phases, and interference to extract a global property in one shot. The problem is contrived, but the techniques — oracle queries, phase kickback, interference-based decision — appear in every major quantum algorithm. Tomorrow we'll see them in Grover's algorithm, which solves a much more practical problem.
