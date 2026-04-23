# day-06/multi_qubit.py
# Working with multi-qubit systems in Qiskit

import numpy as np
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

simulator = AerSimulator()

def tensor_product_demo():
    print("=== Tensor Product Demo ===\n")
    zero = np.array([1, 0])
    one  = np.array([0, 1])
    plus = np.array([1/np.sqrt(2), 1/np.sqrt(2)])
    
    for label, a, b in [
        ("|00⟩", zero, zero), ("|01⟩", zero, one),
        ("|10⟩", one, zero),  ("|11⟩", one, one),
    ]:
        print(f"{label} = {np.kron(a, b)}")
    
    print(f"\n|+⟩ ⊗ |0⟩ = {np.kron(plus, zero).round(3)}")
    print("= (1/√2)(|00⟩ + |10⟩) — a product state")

def cnot_demo():
    print("\n=== CNOT Gate Truth Table ===\n")
    for inp in ['00', '01', '10', '11']:
        qc = QuantumCircuit(2, 2)
        if inp[0] == '1': qc.x(1)
        if inp[1] == '1': qc.x(0)
        qc.cx(1, 0)
        qc.measure([0, 1], [0, 1])
        counts = simulator.run(qc, shots=1).result().get_counts()
        output = list(counts.keys())[0]
        print(f"  |{inp}⟩ → |{output}⟩")
    print("\nCNOT flips target when control is |1⟩")

def state_space_growth():
    print("\n=== Exponential State Space Growth ===\n")
    for n in range(1, 8):
        dim = 2**n
        mem_mb = dim * 16 / 1e6
        print(f"  {n} qubit(s): {dim:4d} states  ({mem_mb:.4f} MB to simulate)")
    print(f"\n  50 qubits: {2**50:.2e} states  (~{2**50*16/1e12:.0f} TB)")

def superposition_of_all_states(n_qubits=3):
    print(f"\n=== {n_qubits}-Qubit Equal Superposition ===\n")
    qc = QuantumCircuit(n_qubits, n_qubits)
    for i in range(n_qubits):
        qc.h(i)
    qc.measure_all()
    print(qc.draw(output='text'))
    
    counts = simulator.run(qc, shots=1000).result().get_counts()
    expected = 1 / (2**n_qubits)
    print(f"\nExpected per state: {expected*100:.2f}%")
    print(f"Distinct states observed: {len(counts)}")
    for state, count in list(sorted(counts.items()))[:8]:
        print(f"  |{state}⟩: {count} ({count/10:.1f}%)")

if __name__ == "__main__":
    tensor_product_demo()
    cnot_demo()
    state_space_growth()
    superposition_of_all_states(3)
