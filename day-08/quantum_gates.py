# day-08/quantum_gates.py
# Demonstrating all major quantum gates

import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Operator, Statevector

def demonstrate_pauli_gates():
    print("=== Pauli Gates ===\n")
    for gate_name, apply_fn in [('X', lambda qc: qc.x(0)),
                                  ('Y', lambda qc: qc.y(0)),
                                  ('Z', lambda qc: qc.z(0))]:
        for label, prep in [('0', lambda qc: None), ('1', lambda qc: qc.x(0))]:
            qc = QuantumCircuit(1)
            prep(qc)
            apply_fn(qc)
            sv = Statevector.from_instruction(qc)
            print(f"  {gate_name}|{label}⟩ = {sv.data.round(3)}")
        print()

def demonstrate_hadamard():
    print("=== Hadamard Gate ===\n")
    qc = QuantumCircuit(1); qc.h(0)
    print(f"H|0⟩ = {Statevector.from_instruction(qc).data.round(3)}")
    
    qc2 = QuantumCircuit(1); qc2.h(0); qc2.h(0)
    print(f"H²|0⟩ = {Statevector.from_instruction(qc2).data.round(3)} (identity)")
    
    qc3 = QuantumCircuit(1); qc3.x(0); qc3.h(0)
    print(f"H|1⟩ = {Statevector.from_instruction(qc3).data.round(3)} (note minus sign)")

def demonstrate_phase_gates():
    print("\n=== Phase Gates on |+⟩ ===\n")
    for name, fn in [('S', lambda qc: qc.s(0)),
                     ('T', lambda qc: qc.t(0)),
                     ('Z', lambda qc: qc.z(0))]:
        qc = QuantumCircuit(1); qc.h(0); fn(qc)
        print(f"  {name}|+⟩ = {Statevector.from_instruction(qc).data.round(3)}")

def demonstrate_cnot():
    print("\n=== CNOT Truth Table ===\n")
    for label, flips in [('|00⟩',[]),('|01⟩',[1]),('|10⟩',[0]),('|11⟩',[0,1])]:
        qc = QuantumCircuit(2)
        for q in flips: qc.x(q)
        qc.cx(0, 1)
        sv = Statevector.from_instruction(qc)
        output = max(range(4), key=lambda i: abs(sv.data[i])**2)
        print(f"  CNOT{label} = |{output:02b}⟩")

def verify_unitarity():
    print("\n=== Unitarity Check (U†U = I) ===\n")
    gates = {
        'H': np.array([[1,1],[1,-1]]) / np.sqrt(2),
        'X': np.array([[0,1],[1,0]], dtype=float),
        'Z': np.array([[1,0],[0,-1]], dtype=float),
        'S': np.array([[1,0],[0,1j]]),
    }
    for name, U in gates.items():
        ok = np.allclose(U.conj().T @ U, np.eye(len(U)))
        print(f"  {name}: unitary = {ok} ✓")

if __name__ == "__main__":
    demonstrate_pauli_gates()
    demonstrate_hadamard()
    demonstrate_phase_gates()
    demonstrate_cnot()
    verify_unitarity()
