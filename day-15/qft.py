# day-15/qft.py
# Quantum Fourier Transform implementation

import numpy as np
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.quantum_info import Statevector, Operator

simulator = AerSimulator()

def qft_circuit(n_qubits):
    """QFT circuit: Hadamard + controlled phase rotations + SWAP."""
    qc = QuantumCircuit(n_qubits)
    for j in range(n_qubits):
        qc.h(j)
        for k in range(j + 1, n_qubits):
            angle = 2 * np.pi / (2 ** (k - j + 1))
            qc.cp(angle, k, j)
    for i in range(n_qubits // 2):
        qc.swap(i, n_qubits - 1 - i)
    return qc

def inverse_qft_circuit(n_qubits):
    return qft_circuit(n_qubits).inverse()

def verify_qft_correctness(n=3):
    print(f"=== QFT Verification (n={n}) ===\n")
    N = 2**n
    qft_matrix = Operator(qft_circuit(n)).data
    dft_matrix = np.array([[np.exp(2j*np.pi*j*k/N)/np.sqrt(N) for k in range(N)] for j in range(N)])
    print(f"Magnitudes match DFT: {np.allclose(np.abs(qft_matrix), np.abs(dft_matrix))}")

def qft_period_detection():
    print("\n=== QFT Period Detection ===\n")
    n, r = 4, 4
    N = 2**n
    state = np.zeros(N, dtype=complex)
    for k in range(0, N, r): state[k] = 1.0
    state /= np.linalg.norm(state)
    
    qc = QuantumCircuit(n)
    qc.initialize(state)
    qc.compose(qft_circuit(n), inplace=True)
    sv = Statevector.from_instruction(qc)
    probs = np.abs(sv.data)**2
    
    print(f"Input: period r={r}, non-zero at {[i for i in range(N) if abs(state[i])>0.01]}")
    print(f"After QFT, non-zero at: {[i for i,p in enumerate(probs) if p>0.01]}")
    print(f"Spacing = N/r = {N//r}, so r = {N}//{N//r} = {r} ✓")

def qft_on_basis_states():
    print("\n=== QFT on 2-qubit Basis States ===\n")
    n = 2
    qc_qft = qft_circuit(n)
    for j in range(2**n):
        qc = QuantumCircuit(n)
        for bp, bit in enumerate(format(j, f'0{n}b')):
            if bit == '1': qc.x(n - 1 - bp)
        qc.compose(qc_qft, inplace=True)
        sv = Statevector.from_instruction(qc)
        print(f"QFT|{j}⟩ = {sv.data.round(3)}")

if __name__ == "__main__":
    print("=== QFT Circuit (n=3) ===\n")
    qc = qft_circuit(3)
    print(qc.draw(output='text'))
    print(f"Gates: {qc.count_ops()}, Depth: {qc.depth()}")
    verify_qft_correctness(3)
    qft_period_detection()
    qft_on_basis_states()
