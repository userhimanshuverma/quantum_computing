# Day 5 — Measurement & Probability

## What We're Covering Today

We've talked about measurement in passing. Today we go deep. Measurement is where quantum mechanics meets the classical world — and it's stranger than it first appears.

---

## 1. What Measurement Actually Does

In classical computing, reading a bit doesn't change it. You can check whether a bit is 0 or 1 as many times as you want — it stays the same.

In quantum computing, measurement is a physical interaction that **irreversibly changes the qubit's state**. When you measure a qubit in superposition:

1. The qubit "collapses" to either |0⟩ or |1⟩
2. The outcome is random, with probabilities determined by the amplitudes
3. After measurement, the qubit is in a definite state — the superposition is gone
4. You cannot "undo" a measurement

This is called **wavefunction collapse** (or state collapse). It's not a limitation of our measurement tools — it's a fundamental feature of quantum mechanics.

---

## 2. The Born Rule

The rule connecting amplitudes to probabilities is called the **Born rule**:

```
P(measuring outcome x) = |amplitude of x|²
```

For a qubit state `|ψ⟩ = α|0⟩ + β|1⟩`:
```
P(0) = |α|²
P(1) = |β|²
P(0) + P(1) = |α|² + |β|² = 1  (always)
```

The Born rule is one of the postulates of quantum mechanics — it's not derived from anything deeper. It's how quantum theory connects to experimental results.

---

## 3. Measurement Bases

So far we've measured in the **computational basis** (also called the Z basis): we ask "is the qubit |0⟩ or |1⟩?"

But you can measure in other bases too:

**X basis** (measuring |+⟩ vs |−⟩):
- Apply H gate, then measure in Z basis
- Distinguishes between |+⟩ and |−⟩ states

**Y basis** (measuring |i⟩ vs |−i⟩):
- Apply S†H gate, then measure in Z basis

The choice of measurement basis matters enormously. A qubit in state |+⟩ measured in the Z basis gives 50/50. The same qubit measured in the X basis gives 100% |+⟩.

This is why quantum cryptography works: an eavesdropper who measures in the wrong basis disturbs the state and gets caught.

---

## 4. Partial Measurement (Multi-Qubit Systems)

When you have multiple qubits, you can measure just one of them. This is called a **partial measurement**.

Example: Two qubits in state `(1/√2)(|00⟩ + |11⟩)` (an entangled state — more on this Day 7).

If you measure only the first qubit:
- 50% chance: get 0, state collapses to |00⟩
- 50% chance: get 1, state collapses to |11⟩

The measurement of one qubit instantly determines the state of the other — even if they're far apart. This is entanglement, and we'll explore it deeply on Day 7.

---

## 5. Why You Can't Read All the Information

A qubit in superposition `α|0⟩ + β|1⟩` contains two complex numbers (α and β). That's a lot of information. But when you measure, you get exactly one bit: 0 or 1.

You cannot extract the full amplitudes from a single measurement. To estimate α and β, you'd need to:
1. Prepare the same state many times
2. Measure each copy
3. Use the statistics to estimate the probabilities
4. Infer the amplitudes (up to phase)

This process is called **quantum state tomography**. For n qubits, it requires exponentially many measurements — which is why quantum computers can't simply "output" their full quantum state.

This is a fundamental limitation: quantum information is exponentially rich, but measurement extracts only classical information.

---

## 6. The Measurement Problem

Here's something philosophers and physicists still debate: what actually happens during measurement?

The Copenhagen interpretation says: the wavefunction collapses when measured. But "measurement" is vague — when exactly does collapse happen?

The Many-Worlds interpretation says: the universe splits into branches, one for each outcome. No collapse — just branching.

Decoherence theory says: quantum systems become entangled with their environment, which effectively destroys superposition without any "collapse."

For quantum computing, the practical answer is: it doesn't matter which interpretation is correct. The Born rule gives correct predictions. We use it.

---

## Key Takeaways

- Measurement collapses a qubit's superposition to a definite 0 or 1
- The Born rule: P(outcome) = |amplitude|²
- Measurement is irreversible — you cannot undo it
- You can measure in different bases (Z, X, Y) — the basis choice matters
- A single measurement extracts only 1 bit from a qubit's full state
- Partial measurement of multi-qubit systems affects the unmeasured qubits too

---

## Code: Measurement Statistics and Bases

```python
# day-05/measurement.py
# Exploring quantum measurement in different bases

from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt
import numpy as np

simulator = AerSimulator()

def measure_in_z_basis(state_prep_circuit, shots=1000):
    """Measure in the standard computational (Z) basis."""
    qc = state_prep_circuit.copy()
    qc.measure_all()
    job = simulator.run(qc, shots=shots)
    return job.result().get_counts()

def measure_in_x_basis(state_prep_circuit, shots=1000):
    """
    Measure in the X basis (distinguishes |+⟩ from |−⟩).
    To measure in X basis: apply H, then measure in Z basis.
    """
    qc = state_prep_circuit.copy()
    qc.h(0)          # Rotate to X basis
    qc.measure_all()
    job = simulator.run(qc, shots=shots)
    return job.result().get_counts()

def demonstrate_basis_dependence():
    """
    Show that the same state gives different results in different bases.
    |+⟩ state: 50/50 in Z basis, 100% in X basis.
    """
    print("=== Basis Dependence of Measurement ===\n")
    
    # Prepare |+⟩ state
    qc_plus = QuantumCircuit(1)
    qc_plus.h(0)   # |0⟩ → |+⟩
    
    print("State: |+⟩ = (1/√2)(|0⟩ + |1⟩)")
    
    z_counts = measure_in_z_basis(qc_plus)
    print(f"\nMeasured in Z basis (should be 50/50):")
    for state, count in sorted(z_counts.items()):
        print(f"  |{state}⟩: {count} ({count/10:.1f}%)")
    
    x_counts = measure_in_x_basis(qc_plus)
    print(f"\nMeasured in X basis (should be 100% |+⟩ = '0' in X basis):")
    for state, count in sorted(x_counts.items()):
        print(f"  |{state}⟩: {count} ({count/10:.1f}%)")
    
    print("\n--- Now with |−⟩ state ---")
    qc_minus = QuantumCircuit(1)
    qc_minus.x(0)
    qc_minus.h(0)   # |1⟩ → |−⟩
    
    z_counts2 = measure_in_z_basis(qc_minus)
    print(f"\nState |−⟩ in Z basis (should be 50/50):")
    for state, count in sorted(z_counts2.items()):
        print(f"  |{state}⟩: {count} ({count/10:.1f}%)")
    
    x_counts2 = measure_in_x_basis(qc_minus)
    print(f"\nState |−⟩ in X basis (should be 100% |−⟩ = '1' in X basis):")
    for state, count in sorted(x_counts2.items()):
        print(f"  |{state}⟩: {count} ({count/10:.1f}%)")


def demonstrate_state_tomography():
    """
    Estimate a qubit's state by measuring many copies in multiple bases.
    This is quantum state tomography (simplified).
    """
    print("\n=== Simplified Quantum State Tomography ===\n")
    
    # Create a "mystery" state — we'll try to figure out its angles
    # State: cos(π/6)|0⟩ + sin(π/6)|1⟩  (θ = π/3, φ = 0)
    theta = np.pi / 3   # 60 degrees
    
    def prepare_mystery():
        qc = QuantumCircuit(1)
        qc.ry(theta, 0)   # Ry rotation creates real-amplitude superposition
        return qc
    
    shots = 2000
    
    # Measure in Z basis
    z_counts = measure_in_z_basis(prepare_mystery(), shots)
    p0_z = z_counts.get('0', 0) / shots
    p1_z = z_counts.get('1', 0) / shots
    
    # Measure in X basis
    x_counts = measure_in_x_basis(prepare_mystery(), shots)
    p0_x = x_counts.get('0', 0) / shots
    p1_x = x_counts.get('1', 0) / shots
    
    print(f"Mystery state measurements ({shots} shots each):")
    print(f"  Z basis: P(0)={p0_z:.3f}, P(1)={p1_z:.3f}")
    print(f"  X basis: P(0)={p0_x:.3f}, P(1)={p1_x:.3f}")
    
    # Estimate theta from Z measurements
    estimated_theta = 2 * np.arccos(np.sqrt(p0_z))
    print(f"\nEstimated θ from Z measurements: {np.degrees(estimated_theta):.1f}°")
    print(f"True θ: {np.degrees(theta):.1f}°")
    print(f"\nKey insight: We needed {shots*2} measurements to estimate just 1 angle.")
    print(f"For n qubits, tomography requires exponentially more measurements.")


def demonstrate_measurement_disturbance():
    """
    Show that measuring a qubit destroys its superposition.
    """
    print("\n=== Measurement Destroys Superposition ===\n")
    
    # Without intermediate measurement: H then H = identity
    qc_no_measure = QuantumCircuit(1, 1)
    qc_no_measure.h(0)
    qc_no_measure.h(0)   # Second H undoes the first
    qc_no_measure.measure(0, 0)
    
    # With intermediate measurement: H, measure, H
    qc_with_measure = QuantumCircuit(1, 2)
    qc_with_measure.h(0)
    qc_with_measure.measure(0, 0)   # Collapse!
    qc_with_measure.h(0)            # H on collapsed state
    qc_with_measure.measure(0, 1)
    
    job1 = simulator.run(qc_no_measure, shots=1000)
    counts1 = job1.result().get_counts()
    
    job2 = simulator.run(qc_with_measure, shots=1000)
    counts2 = job2.result().get_counts()
    
    print("H → H (no measurement): should give 100% |0⟩")
    for state, count in sorted(counts1.items()):
        print(f"  |{state}⟩: {count} ({count/10:.1f}%)")
    
    print("\nH → Measure → H: measurement destroys superposition")
    print("Final result should be 50/50 (not 100% |0⟩)")
    # Count final bit only
    final_0 = sum(v for k, v in counts2.items() if k[0] == '0')
    final_1 = sum(v for k, v in counts2.items() if k[0] == '1')
    print(f"  Final |0⟩: {final_0} ({final_0/10:.1f}%)")
    print(f"  Final |1⟩: {final_1} ({final_1/10:.1f}%)")


if __name__ == "__main__":
    demonstrate_basis_dependence()
    demonstrate_state_tomography()
    demonstrate_measurement_disturbance()
```

**To run:**
```bash
python day-05/measurement.py
```

---

## Summary

Measurement is the bridge between the quantum and classical worlds. It's irreversible, basis-dependent, and fundamentally probabilistic. The Born rule tells us exactly how to compute probabilities from amplitudes. Understanding measurement deeply is essential — every quantum algorithm ends with a measurement, and the entire design of the algorithm is about making the right answer highly probable at that moment.

Tomorrow we move to multi-qubit systems — where things get exponentially more interesting.
