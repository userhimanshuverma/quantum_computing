# Day 6 — Multi-Qubit Systems

## What We're Covering Today

A single qubit is interesting. Multiple qubits together are where quantum computing becomes powerful. Today we learn how to describe and work with systems of multiple qubits.

---

## 1. Combining Qubits — The Tensor Product

When you have two independent qubits, their combined state is described by the **tensor product** of their individual states.

If qubit A is in state `|a⟩` and qubit B is in state `|b⟩`, the combined state is:

```
|a⟩ ⊗ |b⟩   (written as |ab⟩ for short)
```

### Example: Two qubits both in |0⟩

```
|0⟩ ⊗ |0⟩ = |00⟩

As vectors:
[1]   [1]   [1×1]   [1]
[0] ⊗ [0] = [1×0] = [0]
            [0×1]   [0]
            [0×0]   [0]
```

The combined state is a 4-component vector. This represents the 4 possible states: |00⟩, |01⟩, |10⟩, |11⟩.

### The Exponential Growth

| Qubits | State space size | Classical bits needed to simulate |
|---|---|---|
| 1 | 2 | 2 |
| 2 | 4 | 4 |
| 3 | 8 | 8 |
| 10 | 1,024 | 1,024 |
| 30 | ~1 billion | ~1 billion |
| 50 | ~10^15 | ~10^15 |
| 300 | ~10^90 | More than atoms in universe |

This is why simulating quantum computers on classical computers becomes impossible for large systems — and why quantum computers are potentially powerful.

---

## 2. The Computational Basis for Multiple Qubits

For 2 qubits, the computational basis has 4 states:

```
|00⟩ = [1, 0, 0, 0]ᵀ   ← both qubits are 0
|01⟩ = [0, 1, 0, 0]ᵀ   ← first qubit 0, second qubit 1
|10⟩ = [0, 0, 1, 0]ᵀ   ← first qubit 1, second qubit 0
|11⟩ = [0, 0, 0, 1]ᵀ   ← both qubits are 1
```

A general 2-qubit state is a superposition of all four:

```
|ψ⟩ = α₀₀|00⟩ + α₀₁|01⟩ + α₁₀|10⟩ + α₁₁|11⟩
```

With the constraint: `|α₀₀|² + |α₀₁|² + |α₁₀|² + |α₁₁|² = 1`

---

## 3. Product States vs Entangled States

Not all 2-qubit states can be written as a tensor product of two single-qubit states. This is the key distinction:

**Product state** (separable): Can be written as `|a⟩ ⊗ |b⟩`
```
|+⟩ ⊗ |0⟩ = (1/√2)(|00⟩ + |10⟩)
```
The two qubits are independent — measuring one tells you nothing about the other.

**Entangled state**: Cannot be written as a tensor product
```
(1/√2)(|00⟩ + |11⟩)
```
This cannot be factored into `|a⟩ ⊗ |b⟩` for any single-qubit states |a⟩ and |b⟩. The qubits are correlated — measuring one instantly determines the other.

We'll explore entanglement deeply tomorrow.

---

## 4. Multi-Qubit Gates

Gates on multiple qubits are represented by larger matrices. For 2 qubits, gates are 4×4 matrices.

### The CNOT Gate (Controlled-NOT)

The most important 2-qubit gate. It has a **control qubit** and a **target qubit**:
- If control = 0: do nothing to target
- If control = 1: flip the target (apply X gate)

```
CNOT matrix:
[1  0  0  0]
[0  1  0  0]
[0  0  0  1]
[0  0  1  0]

Truth table:
|00⟩ → |00⟩  (control=0, target unchanged)
|01⟩ → |01⟩  (control=0, target unchanged)
|10⟩ → |11⟩  (control=1, target flipped)
|11⟩ → |10⟩  (control=1, target flipped)
```

The CNOT gate is the quantum equivalent of a controlled operation. Combined with single-qubit gates, it forms a **universal gate set** — you can build any quantum computation from these.

---

## 5. ASCII Circuit Diagram

```
2-qubit circuit with CNOT:

q0: ──[H]──●──
           │
q1: ───────⊕──

● = control qubit
⊕ = target qubit (X applied if control is |1⟩)

This circuit creates the Bell state (1/√2)(|00⟩ + |11⟩)
```

---

## Key Takeaways

- n qubits have a 2^n dimensional state space — exponential growth
- The tensor product combines individual qubit states into a joint state
- A general n-qubit state is a superposition of all 2^n basis states
- Product states are separable; entangled states cannot be factored
- The CNOT gate is the fundamental 2-qubit gate
- CNOT + single-qubit gates = universal quantum computation

---

## Code: Multi-Qubit Systems

```python
# day-06/multi_qubit.py
# Working with multi-qubit systems in Qiskit

import numpy as np
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.quantum_info import Statevector
import matplotlib.pyplot as plt

simulator = AerSimulator()

def tensor_product_demo():
    """Show how tensor products combine qubit states."""
    print("=== Tensor Product Demo ===\n")
    
    # |0⟩ ⊗ |0⟩ = |00⟩
    zero = np.array([1, 0])
    one  = np.array([0, 1])
    
    state_00 = np.kron(zero, zero)
    state_01 = np.kron(zero, one)
    state_10 = np.kron(one, zero)
    state_11 = np.kron(one, one)
    
    print("|00⟩ =", state_00)
    print("|01⟩ =", state_01)
    print("|10⟩ =", state_10)
    print("|11⟩ =", state_11)
    
    # Superposition of first qubit
    plus = np.array([1/np.sqrt(2), 1/np.sqrt(2)])
    state_plus_0 = np.kron(plus, zero)
    print(f"\n|+⟩ ⊗ |0⟩ = {state_plus_0.round(3)}")
    print("This is (1/√2)(|00⟩ + |10⟩) — a product state")


def cnot_demo():
    """Demonstrate the CNOT gate."""
    print("\n=== CNOT Gate Demo ===\n")
    
    # CNOT truth table
    inputs = ['00', '01', '10', '11']
    
    for inp in inputs:
        qc = QuantumCircuit(2, 2)
        # Prepare input state
        if inp[0] == '1':
            qc.x(1)   # qubit 1 is the first (leftmost) in Qiskit notation
        if inp[1] == '1':
            qc.x(0)
        
        # Apply CNOT: qubit 1 controls qubit 0
        qc.cx(1, 0)
        qc.measure([0, 1], [0, 1])
        
        job = simulator.run(qc, shots=1)
        counts = job.result().get_counts()
        output = list(counts.keys())[0]
        print(f"  |{inp}⟩ → |{output}⟩")
    
    print("\nCNOT flips the target qubit when control is |1⟩")


def state_space_growth():
    """Demonstrate exponential state space growth."""
    print("\n=== State Space Growth ===\n")
    
    for n in range(1, 8):
        dim = 2**n
        print(f"  {n} qubit(s): {dim:4d} basis states, "
              f"needs {dim * 16} bytes to simulate (complex128)")
    
    print(f"\n  50 qubits: {2**50:.2e} states")
    print(f"  Memory needed: {2**50 * 16 / 1e12:.1f} TB")
    print(f"  This is why classical simulation of large quantum systems is impossible.")


def superposition_of_all_states(n_qubits):
    """
    Apply H to all qubits to create equal superposition of all 2^n states.
    """
    print(f"\n=== {n_qubits}-Qubit Equal Superposition ===\n")
    
    qc = QuantumCircuit(n_qubits, n_qubits)
    for i in range(n_qubits):
        qc.h(i)
    qc.measure_all()
    
    print(f"Circuit (H on all {n_qubits} qubits):")
    print(qc.draw(output='text'))
    
    job = simulator.run(qc, shots=1000)
    counts = job.result().get_counts()
    
    expected_prob = 1 / (2**n_qubits)
    print(f"\nExpected probability per state: {expected_prob:.4f} ({expected_prob*100:.2f}%)")
    print(f"Number of distinct states observed: {len(counts)}")
    print(f"Sample of results:")
    for state, count in list(sorted(counts.items()))[:8]:
        print(f"  |{state}⟩: {count} ({count/10:.1f}%)")


if __name__ == "__main__":
    tensor_product_demo()
    cnot_demo()
    state_space_growth()
    superposition_of_all_states(3)
```

**To run:**
```bash
python day-06/multi_qubit.py
```

---

## Summary

Multiple qubits combine via tensor products, creating exponentially large state spaces. This exponential scaling is both the power and the challenge of quantum computing — it enables representing vast superpositions, but makes classical simulation intractable. The CNOT gate is the key 2-qubit operation. Tomorrow we'll see what happens when qubits become entangled — one of the most profound phenomena in quantum mechanics.
