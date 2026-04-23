# day-21/final_project.py
# Complete quantum search application — integrating all 21 days

import numpy as np
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, depolarizing_error
from qiskit.quantum_info import Statevector
import matplotlib.pyplot as plt

simulator = AerSimulator()

DATABASE = {0:"Alice",1:"Bob",2:"Charlie",3:"Diana",4:"Eve",5:"Frank",6:"Grace",7:"Heidi"}

def grover_oracle(n, target):
    qc = QuantumCircuit(n)
    bits = format(target, f'0{n}b')
    for i, b in enumerate(reversed(bits)):
        if b == '0': qc.x(i)
    if n == 1: qc.z(0)
    elif n == 2: qc.cz(0, 1)
    else:
        qc.h(n-1); qc.mcx(list(range(n-1)), n-1); qc.h(n-1)
    for i, b in enumerate(reversed(bits)):
        if b == '0': qc.x(i)
    return qc

def grover_diffusion(n):
    qc = QuantumCircuit(n)
    for i in range(n): qc.h(i)
    for i in range(n): qc.x(i)
    if n == 1: qc.z(0)
    elif n == 2: qc.cz(0, 1)
    else:
        qc.h(n-1); qc.mcx(list(range(n-1)), n-1); qc.h(n-1)
    for i in range(n): qc.x(i)
    for i in range(n): qc.h(i)
    return qc

def build_grover(n, target, iters):
    qc = QuantumCircuit(n, n)
    for i in range(n): qc.h(i)
    for _ in range(iters):
        qc.compose(grover_oracle(n, target), inplace=True)
        qc.compose(grover_diffusion(n), inplace=True)
    qc.measure_all()
    return qc

def quantum_search_demo(target_name):
    print(f"\n=== Quantum Search: '{target_name}' ===\n")
    n = 3
    N = 2**n
    target_idx = {v:k for k,v in DATABASE.items()}[target_name]
    iters = max(1, round(np.pi/4*np.sqrt(N)))
    target_str = format(target_idx, f'0{n}b')
    
    print(f"Database: {DATABASE}")
    print(f"Target: '{target_name}' at index {target_idx}, optimal iters={iters}\n")
    
    # Ideal
    qc = build_grover(n, target_idx, iters)
    counts = simulator.run(qc, shots=1000).result().get_counts()
    success = counts.get(target_str, 0) / 1000
    top = max(counts, key=counts.get)
    print(f"Ideal: success={success*100:.1f}%, found='{DATABASE[int(top,2)]}'")
    
    # Noisy
    nm = NoiseModel()
    nm.add_all_qubit_quantum_error(depolarizing_error(0.005, 1), ['h','x'])
    nm.add_all_qubit_quantum_error(depolarizing_error(0.01, 2), ['cx'])
    noisy_counts = AerSimulator(noise_model=nm).run(qc, shots=1000).result().get_counts()
    noisy_success = noisy_counts.get(target_str, 0) / 1000
    print(f"Noisy: success={noisy_success*100:.1f}% (degradation={(success-noisy_success)*100:.1f}%)")
    
    return counts, target_idx

def plot_analysis(target_idx, n=3):
    N = 2**n
    optimal = int(np.pi/4*np.sqrt(N))
    probs = []
    for iters in range(optimal + 3):
        qc = QuantumCircuit(n)
        for i in range(n): qc.h(i)
        for _ in range(iters):
            qc.compose(grover_oracle(n, target_idx), inplace=True)
            qc.compose(grover_diffusion(n), inplace=True)
        sv = Statevector.from_instruction(qc)
        probs.append(abs(sv.data[target_idx])**2)
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
    fig.suptitle("Day 21 Final Project — Quantum Search Analysis", fontsize=13)
    
    ax1.plot(probs, 'o-', color='#7c3aed', lw=2)
    ax1.axvline(x=optimal, color='#db2777', ls='--', label=f'Optimal ({optimal})')
    ax1.axhline(y=1/N, color='gray', ls=':', label=f'Initial 1/N')
    ax1.set_xlabel('Iterations'); ax1.set_ylabel('P(target)')
    ax1.set_title('Amplitude Amplification'); ax1.legend(); ax1.grid(alpha=0.3)
    
    counts = simulator.run(build_grover(n, target_idx, optimal), shots=1000).result().get_counts()
    heights = [counts.get(format(i,f'0{n}b'),0)/1000 for i in range(N)]
    colors = ['#fbbf24' if i==target_idx else '#4f46e5' for i in range(N)]
    ax2.bar(range(N), heights, color=colors, edgecolor='white')
    ax2.set_xticks(range(N))
    ax2.set_xticklabels([f"|{format(i,f'0{n}b')}⟩\n{DATABASE[i]}" for i in range(N)], fontsize=7)
    ax2.set_ylabel('Probability'); ax2.set_title('Final Distribution'); ax2.grid(axis='y', alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('day-21/final_project_analysis.png', dpi=100, bbox_inches='tight')
    plt.show()
    print("Saved: day-21/final_project_analysis.png")

if __name__ == "__main__":
    counts, target_idx = quantum_search_demo("Grace")
    plot_analysis(target_idx)
    print("\n=== 21 Days Complete ===")
    print("You understand: qubits, superposition, entanglement, interference,")
    print("gates, circuits, Deutsch-Jozsa, Grover, QFT, Shor, hardware, noise, QEC.")
    print("Next: IBM Quantum (quantum.ibm.com) for real hardware experiments.")
