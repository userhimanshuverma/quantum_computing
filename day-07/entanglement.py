# day-07/entanglement.py
# Creating and verifying entanglement using Qiskit

from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.quantum_info import Statevector
import numpy as np

simulator = AerSimulator()

def create_bell_state():
    qc = QuantumCircuit(2)
    qc.h(0)
    qc.cx(0, 1)
    return qc

def demonstrate_perfect_correlation():
    print("=== Bell State Measurement Correlations ===\n")
    qc = create_bell_state()
    qc.measure_all()
    counts = simulator.run(qc, shots=1000).result().get_counts()
    print("Bell state |Φ+⟩ = (1/√2)(|00⟩ + |11⟩)")
    print("Results (only |00⟩ and |11⟩ should appear):")
    for state, count in sorted(counts.items()):
        print(f"  |{state}⟩: {count} ({count/10:.1f}%)")

def all_bell_states():
    print("\n=== All Four Bell States ===\n")
    configs = [
        ("|Φ+⟩", []),
        ("|Φ-⟩", ['z0']),
        ("|Ψ+⟩", ['x0']),
        ("|Ψ-⟩", ['x0', 'z0']),
    ]
    for label, ops in configs:
        qc = QuantumCircuit(2)
        qc.h(0); qc.cx(0, 1)
        for op in ops:
            gate, qubit = op[0], int(op[1])
            if gate == 'z': qc.z(qubit)
            if gate == 'x': qc.x(qubit)
        sv = Statevector.from_instruction(qc)
        qc.measure_all()
        counts = simulator.run(qc, shots=500).result().get_counts()
        print(f"{label}: {sv.data.round(3)}")
        print(f"  Measurements: {dict(sorted(counts.items()))}\n")

def superdense_coding():
    print("=== Superdense Coding: 2 bits via 1 qubit ===\n")
    for msg in ['00', '01', '10', '11']:
        qc = QuantumCircuit(2, 2)
        qc.h(0); qc.cx(0, 1)          # Create Bell pair
        if msg == '01': qc.x(0)
        elif msg == '10': qc.z(0)
        elif msg == '11': qc.x(0); qc.z(0)
        qc.cx(0, 1); qc.h(0)          # Bob decodes
        qc.measure([0, 1], [0, 1])
        counts = simulator.run(qc, shots=100).result().get_counts()
        decoded = list(counts.keys())[0][::-1]
        print(f"  Alice sends '{msg}' → Bob decodes '{decoded}' {'✓' if decoded == msg else '✗'}")

if __name__ == "__main__":
    demonstrate_perfect_correlation()
    all_bell_states()
    superdense_coding()
