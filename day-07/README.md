# Day 7 — Entanglement

## What We're Covering Today

Entanglement is the most counterintuitive phenomenon in quantum mechanics — and one of the most powerful resources in quantum computing. Einstein called it "spooky action at a distance." Today we'll understand exactly what it is, why it's not magic, and how it's used.

---

## 1. What Entanglement Is

Two qubits are **entangled** when their quantum states cannot be described independently. The state of the pair is a single, inseparable quantum state.

The simplest entangled state is the **Bell state**:

```
|Φ+⟩ = (1/√2)(|00⟩ + |11⟩)
```

This state says: "The two qubits are in a superposition of both-zero and both-one." When you measure one qubit:
- 50% chance: you get 0, and the other qubit is instantly |0⟩
- 50% chance: you get 1, and the other qubit is instantly |1⟩

The outcomes are perfectly correlated — not because the qubits "agreed" beforehand (Bell's theorem rules that out), but because they share a single inseparable quantum state. How to interpret *why* this happens depends on your interpretation of quantum mechanics — but the experimental predictions are unambiguous.

---

## 2. Why It's Not "Hidden Variables"

You might think: "Maybe the qubits secretly decided their values when they were created, and we just don't know them yet."

This was Einstein's intuition. He believed quantum mechanics was incomplete — that there must be "hidden variables" determining the outcomes.

In 1964, physicist John Bell proved that this intuition is wrong. He derived **Bell's inequalities** — mathematical constraints that any hidden-variable theory must satisfy. Experiments have repeatedly shown that quantum mechanics violates these inequalities.

The conclusion: the correlations in entanglement are genuinely non-classical. The qubits don't have predetermined values that were fixed at creation. Beyond that, *what* is actually happening depends on your interpretation of quantum mechanics — Copenhagen says the correlation is created at measurement, Many-Worlds says both outcomes occur in branching universes, and so on. The physics is settled; the metaphysics is not. For quantum computing, the important point is that the correlations are real, non-classical, and experimentally verified.

---

## 3. Creating Entanglement — The Bell Circuit

The standard way to create the Bell state `|Φ+⟩`:

```
Step 1: Start with |00⟩
Step 2: Apply H to qubit 0 → (1/√2)(|0⟩ + |1⟩) ⊗ |0⟩ = (1/√2)(|00⟩ + |10⟩)
Step 3: Apply CNOT (qubit 0 controls qubit 1):
        |00⟩ → |00⟩  (control=0, no flip)
        |10⟩ → |11⟩  (control=1, flip target)
Result: (1/√2)(|00⟩ + |11⟩) = |Φ+⟩
```

Circuit:
```
q0: ──[H]──●──
           │
q1: ───────⊕──
```

---

## 4. The Four Bell States

There are four maximally entangled 2-qubit states, called Bell states:

```
|Φ+⟩ = (1/√2)(|00⟩ + |11⟩)   ← most common
|Φ-⟩ = (1/√2)(|00⟩ - |11⟩)
|Ψ+⟩ = (1/√2)(|01⟩ + |10⟩)
|Ψ-⟩ = (1/√2)(|01⟩ - |10⟩)
```

These form a complete basis for 2-qubit states. Any 2-qubit state can be expressed as a combination of Bell states.

---

## 5. Entanglement Does NOT Allow Faster-Than-Light Communication

This is a common misconception. When Alice measures her qubit and gets 0, Bob's qubit instantly becomes |0⟩. But:

- Alice gets a random result (0 or 1) — she can't control it
- Bob also gets a random result — he can't control it either
- The correlation only becomes apparent when they compare results classically
- No information is transmitted faster than light

Entanglement creates correlations, but those correlations can only be exploited after classical communication. This is why quantum teleportation (Day 21 project) still requires a classical channel.

---

## 6. Uses of Entanglement in Quantum Computing

**Quantum teleportation**: Transfer a qubit's state using entanglement + classical communication

**Superdense coding**: Send 2 classical bits using 1 qubit + 1 pre-shared entangled qubit

**Quantum key distribution (QKD)**: Detect eavesdropping using entanglement

**Quantum algorithms**: Grover's, Shor's, and others use entanglement as a computational resource

**Quantum error correction**: Entanglement enables encoding logical qubits across multiple physical qubits

---

## Key Takeaways

- Entangled qubits share a single quantum state that cannot be factored into individual states
- Measuring one entangled qubit instantly determines the state of its partner
- This is not hidden variables — Bell's theorem proves the correlations are genuinely quantum
- Entanglement does not allow faster-than-light communication
- The Bell state `(1/√2)(|00⟩ + |11⟩)` is created with H + CNOT
- Entanglement is a key resource in quantum algorithms and quantum communication

---

## Code: Creating and Measuring Entanglement

```python
# day-07/entanglement.py
# Creating and verifying entanglement using Qiskit

from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.quantum_info import Statevector, partial_trace, entropy
import numpy as np

simulator = AerSimulator()

def create_bell_state():
    """Create the Bell state |Φ+⟩ = (1/√2)(|00⟩ + |11⟩)."""
    qc = QuantumCircuit(2)
    qc.h(0)      # Put qubit 0 in superposition
    qc.cx(0, 1)  # CNOT: qubit 0 controls qubit 1
    return qc

def demonstrate_perfect_correlation():
    """
    Show that measuring entangled qubits gives perfectly correlated results.
    """
    print("=== Bell State Measurement Correlations ===\n")
    
    qc = create_bell_state()
    qc.measure_all()
    
    job = simulator.run(qc, shots=1000)
    counts = job.result().get_counts()
    
    print("Bell state |Φ+⟩ = (1/√2)(|00⟩ + |11⟩)")
    print(f"\nMeasurement results (1000 shots):")
    for state, count in sorted(counts.items()):
        print(f"  |{state}⟩: {count} ({count/10:.1f}%)")
    
    print("\nObservation: Only |00⟩ and |11⟩ appear — never |01⟩ or |10⟩")
    print("The qubits are always in the same state when measured.")
    print("This is perfect correlation — impossible to explain classically")
    print("without the qubits 'knowing' each other's outcome in advance.")

def all_bell_states():
    """Create and verify all four Bell states."""
    print("\n=== All Four Bell States ===\n")
    
    bell_circuits = {
        "|Φ+⟩ = (1/√2)(|00⟩ + |11⟩)": lambda qc: (qc.h(0), qc.cx(0,1)),
        "|Φ-⟩ = (1/√2)(|00⟩ - |11⟩)": lambda qc: (qc.h(0), qc.cx(0,1), qc.z(0)),
        "|Ψ+⟩ = (1/√2)(|01⟩ + |10⟩)": lambda qc: (qc.h(0), qc.cx(0,1), qc.x(0)),
        "|Ψ-⟩ = (1/√2)(|01⟩ - |10⟩)": lambda qc: (qc.h(0), qc.cx(0,1), qc.x(0), qc.z(0)),
    }
    
    for label, build in bell_circuits.items():
        qc = QuantumCircuit(2)
        build(qc)
        sv = Statevector.from_instruction(qc)
        print(f"{label}")
        print(f"  State vector: {sv.data.round(3)}")
        
        # Measure
        qc_m = qc.copy()
        qc_m.measure_all()
        counts = simulator.run(qc_m, shots=500).result().get_counts()
        print(f"  Measurements: {dict(sorted(counts.items()))}\n")

def entanglement_vs_classical_correlation():
    """
    Compare entangled correlation with classical correlation.
    Classical: two coins flipped together (always same result)
    Quantum: Bell state (same result, but in superposition until measured)
    """
    print("=== Entanglement vs Classical Correlation ===\n")
    
    # Classical correlation: prepare |00⟩ or |11⟩ randomly
    # This mimics "hidden variables" — the result is predetermined
    classical_results = []
    for _ in range(500):
        if np.random.random() < 0.5:
            classical_results.append('00')
        else:
            classical_results.append('11')
    
    c_00 = classical_results.count('00')
    c_11 = classical_results.count('11')
    print(f"Classical correlation (predetermined):")
    print(f"  |00⟩: {c_00}, |11⟩: {c_11}")
    print(f"  Looks the same as entanglement in Z basis!")
    
    print(f"\nBut measure in X basis — this is where they differ:")
    print(f"(Bell's inequality test — requires measuring in multiple bases)")
    print(f"Quantum mechanics violates Bell's inequalities; classical correlations don't.")
    print(f"This has been experimentally verified many times.")

def superdense_coding():
    """
    Demonstrate superdense coding: send 2 classical bits using 1 qubit.
    Requires pre-shared entanglement.
    """
    print("\n=== Superdense Coding Demo ===\n")
    print("Alice wants to send 2 classical bits to Bob using 1 qubit.")
    print("They share a Bell pair in advance.\n")
    
    messages = ['00', '01', '10', '11']
    
    for msg in messages:
        # Step 1: Create shared Bell pair
        qc = QuantumCircuit(2, 2)
        qc.h(0)
        qc.cx(0, 1)
        
        # Step 2: Alice encodes her 2-bit message by operating on qubit 0
        if msg == '00':
            pass           # Identity — send |Φ+⟩
        elif msg == '01':
            qc.x(0)        # X gate — send |Ψ+⟩
        elif msg == '10':
            qc.z(0)        # Z gate — send |Φ-⟩
        elif msg == '11':
            qc.x(0)        # XZ gate — send |Ψ-⟩
            qc.z(0)
        
        # Step 3: Bob decodes by applying CNOT then H
        qc.cx(0, 1)
        qc.h(0)
        qc.measure([0, 1], [0, 1])
        
        counts = simulator.run(qc, shots=100).result().get_counts()
        decoded = list(counts.keys())[0]
        print(f"  Alice sends '{msg}' → Bob decodes '{decoded[::-1]}' ✓")

if __name__ == "__main__":
    demonstrate_perfect_correlation()
    all_bell_states()
    entanglement_vs_classical_correlation()
    superdense_coding()
```

**To run:**
```bash
python day-07/entanglement.py
```

---

## Summary

Entanglement is a genuine quantum phenomenon with no classical equivalent. It creates correlations between qubits that persist regardless of distance, but cannot be used to send information faster than light. The Bell state is created with just two gates (H + CNOT) and is the foundation of quantum communication protocols. Tomorrow we'll systematically explore all the quantum gates — the building blocks of quantum circuits.
