# day-14/grover.py
# Full implementation of Grover's algorithm

import numpy as np
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.quantum_info import Statevector
import matplotlib.pyplot as plt

simulator = AerSimulator()

def grover_oracle(n_qubits, target):
    """Phase-flip oracle for the target state."""
    qc = QuantumCircuit(n_qubits)
    target_bits = format(target, f'0{n_qubits}b')
    
    # Flip 0-bits so we can use multi-controlled Z on all-|1⟩
    for i, bit in enumerate(reversed(target_bits)):
        if bit == '0': qc.x(i)
    
    # Multi-controlled Z
    if n_qubits == 1:
        qc.z(0)
    elif n_qubits == 2:
        qc.cz(0, 1)
    else:
        qc.h(n_qubits - 1)
        qc.mcx(list(range(n_qubits - 1)), n_qubits - 1)
        qc.h(n_qubits - 1)
    
    # Undo flips
    for i, bit in enumerate(reversed(target_bits)):
        if bit == '0': qc.x(i)
    return qc

def grover_diffusion(n_qubits):
    """Diffusion operator: 2|s⟩⟨s| - I"""
    qc = QuantumCircuit(n_qubits)
    for i in range(n_qubits): qc.h(i)
    for i in range(n_qubits): qc.x(i)
    
    if n_qubits == 1: qc.z(0)
    elif n_qubits == 2: qc.cz(0, 1)
    else:
        qc.h(n_qubits - 1)
        qc.mcx(list(range(n_qubits - 1)), n_qubits - 1)
        qc.h(n_qubits - 1)
    
    for i in range(n_qubits): qc.x(i)
    for i in range(n_qubits): qc.h(i)
    return qc

def grover_circuit(n_qubits, target, n_iterations=None):
    if n_iterations is None:
        n_iterations = max(1, round(np.pi / 4 * np.sqrt(2**n_qubits)))
    
    qc = QuantumCircuit(n_qubits, n_qubits)
    for i in range(n_qubits): qc.h(i)
    qc.barrier()
    
    oracle = grover_oracle(n_qubits, target)
    diffusion = grover_diffusion(n_qubits)
    
    for _ in range(n_iterations):
        qc.compose(oracle, inplace=True)
        qc.compose(diffusion, inplace=True)
        qc.barrier()
    
    qc.measure_all()
    return qc, n_iterations

def demonstrate_grover():
    print("=== Grover's Algorithm ===\n")
    for n, target, desc in [(2,3,"2q target=|11⟩"), (3,5,"3q target=|101⟩"), (4,9,"4q target=|1001⟩")]:
        qc, n_iter = grover_circuit(n, target)
        counts = simulator.run(qc, shots=1000).result().get_counts()
        target_str = format(target, f'0{n}b')
        success = counts.get(target_str, 0) / 1000
        print(f"{desc}: {n_iter} iterations, success={success*100:.1f}%")
        print(f"  Top: {dict(sorted(counts.items(), key=lambda x:-x[1])[:3])}\n")

def amplitude_evolution(n_qubits=3, target=5):
    print(f"=== Amplitude Evolution (n={n_qubits}, target={target}) ===\n")
    N = 2**n_qubits
    optimal = int(np.pi / 4 * np.sqrt(N))
    amplitudes = []
    
    for n_iter in range(optimal + 3):
        qc = QuantumCircuit(n_qubits)
        for i in range(n_qubits): qc.h(i)
        for _ in range(n_iter):
            qc.compose(grover_oracle(n_qubits, target), inplace=True)
            qc.compose(grover_diffusion(n_qubits), inplace=True)
        sv = Statevector.from_instruction(qc)
        p = abs(sv.data[target])**2
        amplitudes.append(p)
        print(f"  Iter {n_iter}: P(target)={p*100:.1f}%")
    
    plt.figure(figsize=(10, 5))
    plt.plot(amplitudes, 'o-', color='#7c3aed', linewidth=2)
    plt.axvline(x=optimal, color='#db2777', linestyle='--', label=f'Optimal ({optimal})')
    plt.axhline(y=1/N, color='gray', linestyle=':', label=f'Initial 1/N')
    plt.xlabel('Iterations'); plt.ylabel('P(target)')
    plt.title(f"Grover Amplitude Amplification (N={N})")
    plt.legend(); plt.grid(alpha=0.3)
    plt.savefig('day-14/grover_amplitude.png', dpi=100, bbox_inches='tight')
    plt.show()

if __name__ == "__main__":
    demonstrate_grover()
    amplitude_evolution(3, 5)
    print("\n=== Classical vs Quantum ===")
    for n in [4, 8, 16, 20]:
        N = 2**n
        print(f"  N={N:8,}: classical≈{N//2:8,}, quantum≈{int(np.pi/4*np.sqrt(N)):5}")
