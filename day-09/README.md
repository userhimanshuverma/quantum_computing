# Day 9 — Quantum Circuits

## What We're Covering Today

A quantum circuit is a sequence of quantum gates applied to qubits, followed by measurements. It's the standard model for quantum computation. Today we learn how to read, write, and reason about quantum circuits.

---

## 1. The Circuit Model

A quantum circuit has:
- **Qubits**: horizontal lines (wires), each starting in state |0⟩
- **Gates**: boxes or symbols on the wires
- **Measurements**: meter symbols at the end
- **Classical bits**: double lines carrying measurement results

Time flows left to right. Gates are applied in order.

```
     ┌───┐     ┌───┐ ░ ┌─┐
q_0: ┤ H ├──■──┤ H ├─░─┤M├───
     └───┘┌─┴─┐└───┘ ░ └─┘┌─┐
q_1: ─────┤ X ├──────░────┤M├
          └───┘       ░    └─┘
```

---

## 2. Reading a Circuit

Let's trace through the Bell state circuit step by step:

```
q0: ──[H]──●──
           │
q1: ───────⊕──
```

**Step 1**: Both qubits start in |0⟩. Combined state: |00⟩

**Step 2**: H applied to q0:
```
|00⟩ → (1/√2)(|0⟩ + |1⟩) ⊗ |0⟩ = (1/√2)(|00⟩ + |10⟩)
```

**Step 3**: CNOT with q0 as control, q1 as target:
```
|00⟩ → |00⟩  (control=0, no flip)
|10⟩ → |11⟩  (control=1, flip target)
Result: (1/√2)(|00⟩ + |11⟩)
```

---

## 3. Circuit Depth and Width

**Width**: number of qubits (determines memory requirements)

**Depth**: length of the longest path through the circuit (determines time requirements)

```
Depth-1 circuit:
q0: ──[H]──
q1: ──[H]──   ← both gates at same time step

Depth-2 circuit:
q0: ──[H]──●──
           │
q1: ───────⊕──   ← CNOT must wait for H to finish
```

On real hardware, deeper circuits accumulate more errors. Minimizing circuit depth is a key optimization goal.

---

## 4. Composing Circuits

Circuits can be composed — the output of one becomes the input of another. This is how complex algorithms are built from simple building blocks.

```
Teleportation circuit (simplified):
                    ┌───┐      ░ ┌─┐
q_alice: ──[H]──■──┤ H ├──────░─┤M├──────────
                │  └───┘      ░ └─┘  ┌─┐
q_bell0: ───────■─────────────░──────┤M├──────
         ┌───┐  │             ░      └─┘
q_bell1: ┤ H ├──⊕─────────────░──────────[X]─
         └───┘                ░
```

---

## 5. Ancilla Qubits

Many quantum algorithms use **ancilla** (helper) qubits — extra qubits that assist in computation and are reset or discarded afterward. They're like temporary variables in classical programming.

---

## Key Takeaways

- A quantum circuit is a sequence of gates on qubits, read left to right
- Circuit width = number of qubits; depth = longest gate sequence
- Deeper circuits accumulate more errors on real hardware
- Circuits can be composed to build complex algorithms
- Ancilla qubits are helper qubits used temporarily

---

## Code: Building Circuits in Qiskit

```python
# day-09/circuits.py
# Building and analyzing quantum circuits in Qiskit

from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
from qiskit_aer import AerSimulator
from qiskit.quantum_info import Statevector
import matplotlib.pyplot as plt

simulator = AerSimulator()

def bell_state_circuit():
    """Build and analyze the Bell state circuit."""
    print("=== Bell State Circuit ===\n")
    
    qc = QuantumCircuit(2, 2)
    qc.h(0)
    qc.cx(0, 1)
    qc.measure([0, 1], [0, 1])
    
    print(qc.draw(output='text'))
    print(f"\nCircuit depth: {qc.depth()}")
    print(f"Circuit width: {qc.width()} (qubits + classical bits)")
    print(f"Gate counts: {qc.count_ops()}")
    
    counts = simulator.run(qc, shots=1000).result().get_counts()
    print(f"\nResults: {dict(sorted(counts.items()))}")

def ghz_state_circuit(n=3):
    """
    GHZ state: generalization of Bell state to n qubits.
    (1/√2)(|000...0⟩ + |111...1⟩)
    """
    print(f"\n=== {n}-Qubit GHZ State ===\n")
    
    qc = QuantumCircuit(n, n)
    qc.h(0)
    for i in range(1, n):
        qc.cx(0, i)   # Each qubit entangled with qubit 0
    qc.measure_all()
    
    print(qc.draw(output='text'))
    
    counts = simulator.run(qc, shots=1000).result().get_counts()
    print(f"\nResults (only all-0 and all-1 should appear):")
    for state, count in sorted(counts.items()):
        print(f"  |{state}⟩: {count} ({count/10:.1f}%)")

def quantum_teleportation():
    """
    Quantum teleportation circuit.
    Transfers Alice's qubit state to Bob using entanglement + classical communication.
    """
    print("\n=== Quantum Teleportation ===\n")
    print("Goal: Transfer Alice's qubit state to Bob")
    print("Resources: 1 pre-shared Bell pair + 2 classical bits\n")
    
    # We'll teleport the state |+⟩ = (1/√2)(|0⟩ + |1⟩)
    qc = QuantumCircuit(3, 3)
    
    # Qubit 0: Alice's qubit to teleport (prepare in |+⟩)
    qc.h(0)
    qc.barrier()
    
    # Qubits 1,2: Bell pair shared between Alice (q1) and Bob (q2)
    qc.h(1)
    qc.cx(1, 2)
    qc.barrier()
    
    # Alice's Bell measurement
    qc.cx(0, 1)
    qc.h(0)
    qc.barrier()
    
    # Measure Alice's qubits
    qc.measure(0, 0)
    qc.measure(1, 1)
    qc.barrier()
    
    # Bob applies corrections based on Alice's measurement results
    # (classical communication required)
    with qc.if_test((1, 1)):   # if classical bit 1 is 1
        qc.x(2)
    with qc.if_test((0, 1)):   # if classical bit 0 is 1
        qc.z(2)
    
    # Measure Bob's qubit
    qc.measure(2, 2)
    
    print(qc.draw(output='text'))
    
    counts = simulator.run(qc, shots=1000).result().get_counts()
    
    # Bob's qubit is the rightmost bit in Qiskit's notation
    bob_0 = sum(v for k, v in counts.items() if k[0] == '0')
    bob_1 = sum(v for k, v in counts.items() if k[0] == '1')
    
    print(f"\nBob's qubit results (should be ~50/50 since we teleported |+⟩):")
    print(f"  |0⟩: {bob_0} ({bob_0/10:.1f}%)")
    print(f"  |1⟩: {bob_1} ({bob_1/10:.1f}%)")
    print("\nThe state |+⟩ was successfully teleported!")
    print("Note: Alice's original qubit is destroyed (no-cloning theorem).")

def circuit_composition():
    """Show how circuits can be composed."""
    print("\n=== Circuit Composition ===\n")
    
    # Sub-circuit 1: Create superposition
    prep = QuantumCircuit(2, name='Prepare')
    prep.h(0)
    prep.h(1)
    
    # Sub-circuit 2: Entangle
    entangle = QuantumCircuit(2, name='Entangle')
    entangle.cx(0, 1)
    
    # Compose them
    full = QuantumCircuit(2, 2)
    full.compose(prep, inplace=True)
    full.compose(entangle, inplace=True)
    full.measure_all()
    
    print("Composed circuit:")
    print(full.draw(output='text'))
    
    counts = simulator.run(full, shots=1000).result().get_counts()
    print(f"\nResults: {dict(sorted(counts.items()))}")

if __name__ == "__main__":
    bell_state_circuit()
    ghz_state_circuit(3)
    quantum_teleportation()
    circuit_composition()
```

**To run:**
```bash
python day-09/circuits.py
```

---

## Interactive Simulation

Open `day-09/index.html` to build simple quantum circuits visually and see the resulting state.

---

## Summary

Quantum circuits are the standard model for quantum computation. They're sequences of gates applied to qubits, read left to right. Circuit depth and width are key metrics — depth determines time and error accumulation, width determines qubit requirements. Tomorrow we'll explore interference — the mechanism that makes quantum algorithms actually work.
