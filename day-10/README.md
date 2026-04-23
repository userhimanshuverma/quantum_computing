# Day 10 — Interference

## What We're Covering Today

Interference is the engine behind quantum speedups. Without it, quantum computers would just be expensive random number generators. Today we understand exactly what interference is, why it matters, and how quantum algorithms exploit it.

---

## 1. What Interference Is

Interference is a wave phenomenon. When two waves overlap, they can:
- **Constructively interfere**: amplitudes add up, making the wave larger
- **Destructively interfere**: amplitudes cancel out, making the wave smaller or zero

```
Constructive:    +0.5 + 0.5 = +1.0   (amplified)
Destructive:     +0.5 + (-0.5) = 0   (cancelled)
```

Quantum amplitudes behave like waves. They can be positive, negative, or complex. When quantum states combine, their amplitudes add — and this addition can be constructive or destructive.

---

## 2. Why Interference Matters for Computing

Here's the key insight: **quantum algorithms are designed so that wrong answers interfere destructively and right answers interfere constructively**.

After running a quantum algorithm:
- Wrong answers have near-zero amplitude (cancelled out)
- Right answers have large amplitude (amplified)
- Measuring gives the right answer with high probability

This is not magic — it's careful engineering of quantum phases. The algorithm designer must figure out how to arrange the phases so that the interference pattern favors the correct answer.

---

## 3. A Simple Interference Example

Start with |0⟩. Apply H twice:

```
Step 1: H|0⟩ = (1/√2)(|0⟩ + |1⟩)

Step 2: Apply H to the result. H is linear, so apply it term by term:
  H acts on (1/√2)|0⟩ → (1/√2) · (1/√2)(|0⟩ + |1⟩) = (1/2)(|0⟩ + |1⟩)
  H acts on (1/√2)|1⟩ → (1/√2) · (1/√2)(|0⟩ - |1⟩) = (1/2)(|0⟩ - |1⟩)

Add the two contributions:
  (1/2)(|0⟩ + |1⟩) + (1/2)(|0⟩ - |1⟩)
  = (1/2)|0⟩ + (1/2)|1⟩ + (1/2)|0⟩ - (1/2)|1⟩
  = |0⟩
```

The |1⟩ terms cancelled (destructive interference: +1/2 and -1/2 → 0). The |0⟩ terms doubled (constructive interference: 1/2 + 1/2 → 1). We get back |0⟩ with 100% probability.

This is H² = I — the Hadamard gate is its own inverse. But the mechanism is interference, not coincidence.

---

## 4. The Deutsch-Jozsa Preview

Here's a taste of how interference enables quantum speedup (we'll go deep on Day 13):

**Problem**: You have a function f(x) that's either constant (same output for all inputs) or balanced (half 0, half 1). Determine which.

**Classical**: Need to check at least half the inputs — O(2^(n-1)) queries.

**Quantum**: One query. How?

1. Put all inputs in superposition simultaneously
2. Apply the function (as a quantum oracle)
3. The function's structure creates a specific interference pattern
4. Measure: if constant → all amplitudes constructively interfere to |0...0⟩; if balanced → destructive interference cancels |0...0⟩

The interference pattern encodes global information about the function in a single query.

---

## 5. Phase Kickback

A crucial interference mechanism in quantum algorithms is **phase kickback**.

When you apply a controlled-U gate with the target in an eigenstate of U, the phase "kicks back" to the control qubit:

```
If U|v⟩ = e^(iφ)|v⟩  (|v⟩ is an eigenstate of U with eigenvalue e^(iφ))

Then: CU(|+⟩ ⊗ |v⟩) = (1/√2)(|0⟩ + e^(iφ)|1⟩) ⊗ |v⟩
```

The phase φ is now encoded in the control qubit's amplitude. This is how quantum phase estimation works — and it's the core of Shor's algorithm.

---

## Key Takeaways

- Interference is the addition of quantum amplitudes — constructive or destructive
- Quantum algorithms engineer interference so correct answers are amplified
- H applied twice demonstrates interference: |1⟩ terms cancel, |0⟩ terms reinforce
- Phase kickback transfers phase information from target to control qubits
- Without interference, quantum computers offer no computational advantage
- All major quantum speedups (Grover, Shor, Deutsch-Jozsa) rely on interference

---

## Code: Interference Demonstrations

```python
# day-10/interference.py
# Demonstrating quantum interference

import numpy as np
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.quantum_info import Statevector
import matplotlib.pyplot as plt

simulator = AerSimulator()

def double_hadamard_interference():
    """
    H applied twice = identity.
    The |1⟩ components cancel (destructive interference).
    The |0⟩ components reinforce (constructive interference).
    """
    print("=== Double Hadamard Interference ===\n")
    
    # Track the state at each step
    qc_step1 = QuantumCircuit(1)
    qc_step1.h(0)
    sv1 = Statevector.from_instruction(qc_step1)
    
    qc_step2 = QuantumCircuit(1)
    qc_step2.h(0)
    qc_step2.h(0)
    sv2 = Statevector.from_instruction(qc_step2)
    
    print(f"Start:    |0⟩ = {np.array([1,0])}")
    print(f"After H:  {sv1.data.round(4)}")
    print(f"After HH: {sv2.data.round(4)}")
    print(f"\nThe |1⟩ amplitude cancelled to 0 (destructive interference)")
    print(f"The |0⟩ amplitude doubled back to 1 (constructive interference)")

def phase_interference_demo():
    """
    Show how phase differences create different interference patterns.
    |+⟩ and |−⟩ look identical when measured, but interfere differently.
    """
    print("\n=== Phase Interference ===\n")
    
    # |+⟩ = (1/√2)(|0⟩ + |1⟩) — after H, gives |0⟩
    # |−⟩ = (1/√2)(|0⟩ - |1⟩) — after H, gives |1⟩
    
    for label, prep in [
        ("|+⟩ = H|0⟩", lambda qc: qc.h(0)),
        ("|−⟩ = XH|0⟩", lambda qc: (qc.x(0), qc.h(0))),
    ]:
        qc = QuantumCircuit(1, 1)
        prep(qc)
        sv_before = Statevector.from_instruction(qc)
        
        qc.h(0)   # Apply H to interfere
        sv_after = Statevector.from_instruction(qc)
        
        qc.measure(0, 0)
        counts = simulator.run(qc, shots=1000).result().get_counts()
        
        print(f"State {label}:")
        print(f"  Before H: {sv_before.data.round(3)}")
        print(f"  After H:  {sv_after.data.round(3)}")
        print(f"  Measurement: {dict(sorted(counts.items()))}")
        print()

def multi_path_interference():
    """
    Demonstrate interference in a 2-qubit system.
    Shows how paths through the circuit can constructively/destructively interfere.
    """
    print("=== Multi-Path Interference ===\n")
    
    # Circuit that creates interference between paths
    # H ⊗ H creates superposition of all 4 states
    # Then CNOT creates correlations
    # Then H ⊗ H creates interference
    
    qc = QuantumCircuit(2, 2)
    qc.h(0); qc.h(1)      # Superposition
    qc.cx(0, 1)            # Entangle
    qc.h(0); qc.h(1)      # Interference
    qc.measure_all()
    
    counts = simulator.run(qc, shots=1000).result().get_counts()
    print("H⊗H → CNOT → H⊗H circuit:")
    print("(Creates interference between computational paths)")
    for state, count in sorted(counts.items()):
        print(f"  |{state}⟩: {count} ({count/10:.1f}%)")
    
    print("\nCompare with just H⊗H (no interference):")
    qc2 = QuantumCircuit(2, 2)
    qc2.h(0); qc2.h(1)
    qc2.measure_all()
    counts2 = simulator.run(qc2, shots=1000).result().get_counts()
    for state, count in sorted(counts2.items()):
        print(f"  |{state}⟩: {count} ({count/10:.1f}%)")

def visualize_interference():
    """Plot amplitude interference visually."""
    fig, axes = plt.subplots(1, 3, figsize=(12, 4))
    fig.suptitle("Quantum Interference", fontsize=14)
    
    states_labels = [
        ("After H|0⟩", [1/np.sqrt(2), 1/np.sqrt(2)]),
        ("After H|1⟩", [1/np.sqrt(2), -1/np.sqrt(2)]),
        ("After H(H|0⟩) = |0⟩", [1.0, 0.0]),
    ]
    
    for ax, (label, amps) in zip(axes, states_labels):
        colors = ['#4f46e5' if a >= 0 else '#db2777' for a in amps]
        bars = ax.bar(['|0⟩', '|1⟩'], amps, color=colors, edgecolor='white')
        ax.set_ylim(-1.1, 1.1)
        ax.axhline(0, color='white', linewidth=0.5)
        ax.set_title(label, fontsize=9)
        ax.set_ylabel("Amplitude")
        for bar, amp in zip(bars, amps):
            ax.text(bar.get_x() + bar.get_width()/2,
                   amp + (0.05 if amp >= 0 else -0.1),
                   f'{amp:.3f}', ha='center', fontsize=9)
    
    plt.tight_layout()
    plt.savefig('day-10/interference_plot.png', dpi=100, bbox_inches='tight')
    plt.show()

if __name__ == "__main__":
    double_hadamard_interference()
    phase_interference_demo()
    multi_path_interference()
    visualize_interference()
```

**To run:**
```bash
python day-10/interference.py
```

---

## Summary

Interference is what separates quantum computing from classical probabilistic computing. By carefully engineering the phases of quantum amplitudes, algorithms can make wrong answers cancel and right answers reinforce. This is the mechanism behind every quantum speedup. Tomorrow we'll formalize the linear algebra that underlies all of this.
