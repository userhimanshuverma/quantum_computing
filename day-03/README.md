# Day 3 — Superposition

## What We're Covering Today

Superposition is the most famous — and most misunderstood — concept in quantum computing. Today we'll build a precise, accurate understanding of what it actually means, why it matters, and how to create it.

---

## 1. What Superposition Actually Is

Let's start with what it's NOT:

- It's NOT a qubit randomly switching between 0 and 1
- It's NOT a qubit that's "secretly" 0 or 1 but we don't know which
- It's NOT magic or mystical

Superposition is a **physical state** in which a quantum system genuinely exists in multiple configurations simultaneously. The qubit doesn't have a definite value — the question "is it 0 or 1?" doesn't have an answer until you measure it.

The best analogy: think of a wave on water. A wave isn't "at position A" or "at position B" — it's spread out across space. A qubit in superposition is like that wave — it's spread across both 0 and 1.

When you measure it, the wave "collapses" to a single point — you get a definite answer. But before measurement, the spread-out nature is real and physically meaningful.

---

## 2. Creating Superposition — The Hadamard Gate

The most common way to put a qubit into superposition is with the **Hadamard gate** (H gate).

Starting from |0⟩:

```
H|0⟩ = (1/√2)|0⟩ + (1/√2)|1⟩ = |+⟩
```

Starting from |1⟩:

```
H|1⟩ = (1/√2)|0⟩ - (1/√2)|1⟩ = |−⟩
```

Notice the minus sign in the second case. Both states have equal measurement probabilities (50/50), but they're different quantum states. The minus sign is a **phase** — it affects how the state interferes with other states. This distinction matters enormously for quantum algorithms.

### The Hadamard Matrix

```
H = (1/√2) × [1   1]
              [1  -1]
```

Applying it to |0⟩ = [1, 0]:
```
H|0⟩ = (1/√2) × [1×1 + 1×0] = (1/√2) × [1] = [1/√2]
                 [1×1 + (-1)×0]           [1]   [1/√2]
```

---

## 3. The Phase — Why the Minus Sign Matters

The states |+⟩ and |−⟩ both give 50% probability of measuring 0 or 1. So why are they different?

Apply H again to each:

```
H|+⟩ = H × (1/√2)(|0⟩ + |1⟩) = |0⟩   ← returns to |0⟩
H|−⟩ = H × (1/√2)(|0⟩ - |1⟩) = |1⟩   ← returns to |1⟩
```

The phase difference between |+⟩ and |−⟩ is detectable through interference — not through direct measurement, but through how the state evolves when you apply more gates.

This is the key insight: **phase is invisible to direct measurement but controls interference**. Quantum algorithms are essentially phase engineering — carefully arranging phases so that wrong answers interfere destructively and right answers interfere constructively.

---

## 4. Superposition with Multiple Qubits

With 2 qubits, applying H to each creates a superposition of all 4 possible states:

```
H⊗H|00⟩ = (1/2)(|00⟩ + |01⟩ + |10⟩ + |11⟩)
```

Each state has probability (1/2)² = 1/4 = 25%.

With n qubits, you get a superposition of 2^n states simultaneously. This is where the power comes from — a 50-qubit register in superposition represents 2^50 ≈ 10^15 states at once.

But — and this is critical — you can't just "read out" all those states. When you measure, you get exactly one outcome. The art of quantum computing is manipulating the superposition so that the answer you want has high probability when you measure.

---

## 5. ASCII Diagram — Superposition

```
Classical bit:
  ┌───┐
  │ 0 │  ← definitely 0
  └───┘
  
  ┌───┐
  │ 1 │  ← definitely 1
  └───┘

Qubit in superposition:
  ┌─────────────────────────────┐
  │  0.707|0⟩ + 0.707|1⟩       │
  │                             │
  │  ████████░░░░░░░░░░░░░░░░   │
  │  50% chance of 0            │
  │  50% chance of 1            │
  │                             │
  │  (Both at once, until       │
  │   measurement collapses it) │
  └─────────────────────────────┘
  
After measurement:
  ┌───┐         ┌───┐
  │ 0 │  OR     │ 1 │   (one or the other, randomly)
  └───┘         └───┘
```

---

## Key Takeaways

- Superposition is a real physical state — not randomness or ignorance
- The Hadamard gate creates equal superposition: H|0⟩ = (1/√2)(|0⟩ + |1⟩)
- Phase (the sign of amplitudes) is invisible to measurement but controls interference
- n qubits in superposition represent 2^n states simultaneously
- Measurement collapses superposition to a single definite outcome
- The challenge of quantum computing is engineering interference to make the right answer probable

---

## Code: Superposition with Qiskit

```python
# day-03/superposition.py
# Creating and measuring superposition states using Qiskit

from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt

def single_qubit_superposition():
    """
    Create a single qubit in superposition using the Hadamard gate.
    Measure it 1000 times and observe the 50/50 distribution.
    """
    # Create a quantum circuit with 1 qubit and 1 classical bit
    # The classical bit stores the measurement result
    qc = QuantumCircuit(1, 1)
    
    # Apply Hadamard gate to qubit 0
    # This transforms |0⟩ → (1/√2)(|0⟩ + |1⟩)
    qc.h(0)
    
    # Measure qubit 0, store result in classical bit 0
    qc.measure(0, 0)
    
    print("Circuit:")
    print(qc.draw(output='text'))
    
    # Simulate the circuit
    simulator = AerSimulator()
    
    # Run 1000 shots (measurements)
    job = simulator.run(qc, shots=1000)
    result = job.result()
    counts = result.get_counts()
    
    print(f"\nResults from 1000 measurements:")
    for state, count in sorted(counts.items()):
        print(f"  |{state}⟩: {count} times ({count/10:.1f}%)")
    
    return qc, counts


def phase_difference_demo():
    """
    Demonstrate that |+⟩ and |−⟩ look identical when measured directly,
    but are distinguishable through interference (applying H again).
    """
    print("\n=== Phase Difference Demo ===")
    
    simulator = AerSimulator()
    
    # Circuit 1: H|0⟩ then measure → should give 50/50
    qc1 = QuantumCircuit(1, 1)
    qc1.h(0)          # Create |+⟩
    qc1.measure(0, 0)
    
    # Circuit 2: H|0⟩ then H again → should give 100% |0⟩
    # H applied twice returns to original state: H(H|0⟩) = |0⟩
    qc2 = QuantumCircuit(1, 1)
    qc2.h(0)          # Create |+⟩
    qc2.h(0)          # Apply H again — interference!
    qc2.measure(0, 0)
    
    # Circuit 3: X then H|1⟩ then H again → should give 100% |1⟩
    # H|1⟩ = |−⟩, then H|−⟩ = |1⟩
    qc3 = QuantumCircuit(1, 1)
    qc3.x(0)          # Flip to |1⟩
    qc3.h(0)          # Create |−⟩
    qc3.h(0)          # Apply H again — interference!
    qc3.measure(0, 0)
    
    for label, qc in [("H|0⟩ measured directly", qc1),
                       ("H|0⟩ then H again (should be |0⟩)", qc2),
                       ("H|1⟩ then H again (should be |1⟩)", qc3)]:
        job = simulator.run(qc, shots=1000)
        counts = job.result().get_counts()
        print(f"\n{label}:")
        for state, count in sorted(counts.items()):
            print(f"  |{state}⟩: {count} times ({count/10:.1f}%)")


def multi_qubit_superposition():
    """
    Create superposition of all 4 states with 2 qubits.
    """
    print("\n=== 2-Qubit Superposition ===")
    
    # 2 qubits, 2 classical bits
    qc = QuantumCircuit(2, 2)
    
    # Apply H to both qubits
    qc.h(0)
    qc.h(1)
    
    # Measure both
    qc.measure([0, 1], [0, 1])
    
    print("Circuit:")
    print(qc.draw(output='text'))
    
    simulator = AerSimulator()
    job = simulator.run(qc, shots=1000)
    counts = job.result().get_counts()
    
    print(f"\nResults (should be ~25% each):")
    for state, count in sorted(counts.items()):
        print(f"  |{state}⟩: {count} times ({count/10:.1f}%)")
    
    # Plot
    plot_histogram(counts, title="2-Qubit Superposition")
    plt.savefig('day-03/superposition_histogram.png', dpi=100, bbox_inches='tight')
    plt.show()


if __name__ == "__main__":
    print("=== Single Qubit Superposition ===")
    qc, counts = single_qubit_superposition()
    
    phase_difference_demo()
    multi_qubit_superposition()
    
    print("\n=== Key Insight ===")
    print("Superposition gives equal probability of 0 and 1.")
    print("But the PHASE (sign) of amplitudes controls interference.")
    print("H applied twice returns to the original state — this is interference at work.")
