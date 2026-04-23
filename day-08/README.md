# Day 8 — Quantum Gates

## What We're Covering Today

Quantum gates are the operations that transform qubit states. They're the quantum equivalent of classical logic gates — but with important differences. Today we'll systematically cover all the essential gates, understand what they do geometrically, and see how they combine.

---

## 1. Properties of Quantum Gates

Every quantum gate must be **unitary**. A unitary matrix U satisfies:

```
U† U = I    (U† is the conjugate transpose of U)
```

This means:
- Quantum gates are always reversible (you can undo any gate)
- They preserve the norm of the state vector (probabilities stay summing to 1)
- They correspond to rotations/reflections on the Bloch sphere

This is fundamentally different from classical gates: AND and OR are not reversible (you can't recover the inputs from the output). Quantum gates must be reversible.

---

## 2. Single-Qubit Gates

### Pauli Gates

**X Gate (Quantum NOT)**
```
X = [0  1]    X|0⟩ = |1⟩,  X|1⟩ = |0⟩
    [1  0]
```
180° rotation around X axis. Flips |0⟩ ↔ |1⟩.

**Y Gate**
```
Y = [0  -i]    Y|0⟩ = i|1⟩,  Y|1⟩ = -i|0⟩
    [i   0]
```
180° rotation around Y axis.

**Z Gate (Phase flip)**
```
Z = [1   0]    Z|0⟩ = |0⟩,  Z|1⟩ = -|1⟩
    [0  -1]
```
180° rotation around Z axis. Flips the phase of |1⟩.

### Hadamard Gate
```
H = (1/√2)[1   1]    H|0⟩ = |+⟩,  H|1⟩ = |−⟩
          [1  -1]
```
Creates superposition. Maps between Z and X bases.

### Phase Gates

**S Gate** (90° Z rotation):
```
S = [1  0]    S|0⟩ = |0⟩,  S|1⟩ = i|1⟩
    [0  i]
```

**T Gate** (45° Z rotation):
```
T = [1  0      ]    T|0⟩ = |0⟩,  T|1⟩ = e^(iπ/4)|1⟩
    [0  e^(iπ/4)]
```

**Rz(θ) Gate** (arbitrary Z rotation):
```
Rz(θ) = [e^(-iθ/2)    0      ]
         [0         e^(iθ/2)  ]
```

---

## 3. Two-Qubit Gates

### CNOT (Controlled-X)
```
CX = [1 0 0 0]
     [0 1 0 0]
     [0 0 0 1]
     [0 0 1 0]
```
Flips target qubit if control is |1⟩.

### CZ (Controlled-Z)
```
CZ = [1 0 0  0]
     [0 1 0  0]
     [0 0 1  0]
     [0 0 0 -1]
```
Applies Z to target if control is |1⟩. Symmetric — either qubit can be "control."

### SWAP Gate
```
SWAP = [1 0 0 0]
       [0 0 1 0]
       [0 1 0 0]
       [0 0 0 1]
```
Swaps the states of two qubits.

### Toffoli Gate (CCNOT)
A 3-qubit gate: flips target if both controls are |1⟩. This gate is universal for classical computation — you can build any classical circuit from Toffoli gates.

---

## 4. Universal Gate Sets

A set of gates is **universal** if any quantum computation can be approximated to arbitrary precision using only those gates.

Common universal gate sets:
- `{H, T, CNOT}` — the most common
- `{H, S, CNOT}` — this is the **Clifford group**, which is *not* universal; adding T makes it universal
- `{Rx, Ry, Rz, CNOT}` — continuous rotations (also universal)

The T gate is special: the Clifford group (H, S, CNOT and their combinations) can be efficiently simulated classically using the Gottesman-Knill theorem. Adding T breaks this simulability — it's what makes quantum computation genuinely hard to simulate classically.

---

## 5. Circuit Notation

```
Single-qubit gate:    q: ──[G]──
Controlled gate:      q0: ──●──
                      q1: ──⊕──  (CNOT)
Measurement:          q: ──[M]──╡
```

Gates are applied left to right. The circuit reads like a timeline.

---

## Key Takeaways

- All quantum gates are unitary (reversible, norm-preserving)
- Pauli gates (X, Y, Z) are 180° rotations on the Bloch sphere
- H gate creates superposition; phase gates (S, T) rotate around Z axis
- CNOT is the fundamental 2-qubit gate
- {H, T, CNOT} forms a universal gate set
- The T gate is what separates quantum from classically-simulable computation

---

## Code: Quantum Gates in Qiskit

```python
# day-08/quantum_gates.py
# Demonstrating all major quantum gates

import numpy as np
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.quantum_info import Operator, Statevector

simulator = AerSimulator()

def show_gate_matrix(gate_name, circuit_builder):
    """Show the unitary matrix of a gate."""
    qc = QuantumCircuit(1 if gate_name not in ['CNOT','CZ','SWAP'] else 2)
    circuit_builder(qc)
    op = Operator(qc)
    print(f"\n{gate_name} matrix:")
    print(np.round(op.data, 3))

def demonstrate_pauli_gates():
    print("=== Pauli Gates ===\n")
    
    for gate_name, apply_gate in [('X', lambda qc: qc.x(0)),
                                   ('Y', lambda qc: qc.y(0)),
                                   ('Z', lambda qc: qc.z(0))]:
        print(f"--- {gate_name} Gate ---")
        for input_state, prep in [('|0⟩', lambda qc: None),
                                   ('|1⟩', lambda qc: qc.x(0))]:
            qc = QuantumCircuit(1)
            prep(qc)
            apply_gate(qc)
            sv = Statevector.from_instruction(qc)
            print(f"  {gate_name}|{input_state[1]}⟩ = {sv.data.round(3)}")

def demonstrate_hadamard():
    print("\n=== Hadamard Gate ===\n")
    
    # H creates superposition
    qc = QuantumCircuit(1)
    qc.h(0)
    sv = Statevector.from_instruction(qc)
    print(f"H|0⟩ = {sv.data.round(3)}")
    
    # H applied twice = identity
    qc2 = QuantumCircuit(1)
    qc2.h(0); qc2.h(0)
    sv2 = Statevector.from_instruction(qc2)
    print(f"H²|0⟩ = {sv2.data.round(3)} (back to |0⟩)")
    
    # H on |1⟩
    qc3 = QuantumCircuit(1)
    qc3.x(0); qc3.h(0)
    sv3 = Statevector.from_instruction(qc3)
    print(f"H|1⟩ = {sv3.data.round(3)} (note the minus sign)")

def demonstrate_phase_gates():
    print("\n=== Phase Gates ===\n")
    
    # Start with |+⟩ and apply phase gates
    for gate_name, apply_gate in [
        ('S (90° Z rotation)', lambda qc: qc.s(0)),
        ('T (45° Z rotation)', lambda qc: qc.t(0)),
        ('Z (180° Z rotation)', lambda qc: qc.z(0)),
    ]:
        qc = QuantumCircuit(1)
        qc.h(0)          # Create |+⟩
        apply_gate(qc)   # Apply phase gate
        sv = Statevector.from_instruction(qc)
        print(f"  {gate_name} on |+⟩: {sv.data.round(3)}")

def demonstrate_cnot():
    print("\n=== CNOT Gate ===\n")
    
    inputs = [('|00⟩', []), ('|01⟩', [1]), ('|10⟩', [0]), ('|11⟩', [0,1])]
    
    for label, flips in inputs:
        qc = QuantumCircuit(2)
        for q in flips:
            qc.x(q)
        qc.cx(0, 1)   # qubit 0 controls qubit 1
        sv = Statevector.from_instruction(qc)
        # Find the dominant state
        probs = {f"|{i:02b}⟩": abs(sv.data[i])**2 for i in range(4)}
        output = max(probs, key=probs.get)
        print(f"  CNOT{label} = {output}")

def verify_unitarity():
    """Verify that quantum gates are unitary (U†U = I)."""
    print("\n=== Verifying Unitarity ===\n")
    
    gates = {
        'H': np.array([[1,1],[1,-1]]) / np.sqrt(2),
        'X': np.array([[0,1],[1,0]]),
        'Z': np.array([[1,0],[0,-1]]),
        'S': np.array([[1,0],[0,1j]]),
    }
    
    for name, U in gates.items():
        product = U.conj().T @ U
        is_unitary = np.allclose(product, np.eye(len(U)))
        print(f"  {name}: U†U = I? {is_unitary} ✓")

if __name__ == "__main__":
    demonstrate_pauli_gates()
    demonstrate_hadamard()
    demonstrate_phase_gates()
    demonstrate_cnot()
    verify_unitarity()
    
    print("\n=== Gate Summary ===")
    print("X: flip |0⟩↔|1⟩  (quantum NOT)")
    print("Z: flip phase of |1⟩")
    print("H: create/destroy superposition")
    print("S: 90° phase rotation")
    print("T: 45° phase rotation (key for universality)")
    print("CNOT: entangle qubits, conditional flip")
```

**To run:**
```bash
python day-08/quantum_gates.py
```

---

## Summary

Quantum gates are unitary transformations — reversible operations that preserve probability. The Pauli gates (X, Y, Z) are 180° rotations. H creates superposition. Phase gates (S, T) rotate around the Z axis. CNOT is the key 2-qubit gate. Together, {H, T, CNOT} can approximate any quantum computation. Tomorrow we'll put these gates together into complete quantum circuits.
