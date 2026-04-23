# day-17/quantum_advantage.py
# Comparing quantum and classical approaches

import numpy as np
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, depolarizing_error

simulator = AerSimulator()

def compare_search():
    print("=== Search: Classical O(N) vs Grover O(√N) ===\n")
    print(f"{'N':>12} {'Classical':>12} {'Grover':>10} {'Speedup':>10}")
    print("-" * 48)
    for n in range(4, 25, 2):
        N = 2**n
        c = N // 2
        q = int(np.pi / 4 * np.sqrt(N))
        print(f"{N:>12,} {c:>12,} {q:>10,} {c/q:>9.1f}x")

def compare_factoring():
    print("\n=== Factoring: Classical vs Shor ===\n")
    print(f"{'Bits':>6} {'Classical':>16} {'Shor O(n³)':>14} {'Speedup':>12}")
    print("-" * 52)
    for bits in [64, 128, 256, 512, 1024, 2048]:
        classical = np.exp(1.9 * bits**(1/3) * np.log(bits)**(2/3))
        shor = bits**3
        print(f"{bits:>6} {classical:.2e} {shor:.2e} {classical/shor:.2e}")

def simulate_molecule_comparison():
    print("\n=== Molecular Simulation Memory Requirements ===\n")
    print(f"{'Electrons':>12} {'Classical states':>18} {'Memory':>14}")
    print("-" * 46)
    for n in [2, 5, 10, 20, 30, 50]:
        states = 2**n
        mem_gb = states * 16 / 1e9
        mem_str = f"{mem_gb:.2e} GB" if mem_gb > 1 else f"{mem_gb*1e6:.1f} KB"
        print(f"{n:>12} {states:.2e} {mem_str:>14}")
    print("\nQuantum: n qubits natively represent 2^n states")

def nisq_limitations():
    print("\n=== NISQ Noise vs Circuit Depth ===\n")
    nm = NoiseModel()
    nm.add_all_qubit_quantum_error(depolarizing_error(0.005, 1), ['h'])
    nm.add_all_qubit_quantum_error(depolarizing_error(0.01, 2), ['cx'])
    noisy_sim = AerSimulator(noise_model=nm)
    
    def entropy(counts):
        total = sum(counts.values())
        return -sum((v/total)*np.log2(v/total) for v in counts.values() if v > 0)
    
    print(f"{'Depth':>8} {'Ideal H':>12} {'Noisy H':>12} {'Fidelity':>10}")
    print("-" * 46)
    for depth in [1, 2, 5, 10, 20]:
        qc = QuantumCircuit(5, 5)
        for _ in range(depth):
            for i in range(5): qc.h(i)
            for i in range(4): qc.cx(i, i+1)
        qc.measure_all()
        
        ic = simulator.run(qc, shots=1000).result().get_counts()
        nc = noisy_sim.run(qc, shots=1000).result().get_counts()
        all_s = set(ic) | set(nc)
        fid = sum(min(ic.get(s,0), nc.get(s,0)) for s in all_s) / 1000
        print(f"{depth:>8} {entropy(ic):>12.3f} {entropy(nc):>12.3f} {fid:>10.3f}")

if __name__ == "__main__":
    compare_search()
    compare_factoring()
    simulate_molecule_comparison()
    nisq_limitations()
