# day-19/noise.py
# Simulating quantum noise and decoherence

import numpy as np
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit_aer.noise import (NoiseModel, depolarizing_error,
                               amplitude_damping_error, phase_damping_error)
import matplotlib.pyplot as plt

simulator = AerSimulator()

def demonstrate_bit_flip_noise():
    print("=== Bit Flip Noise ===\n")
    print(f"{'Error rate':>12} {'P(correct)':>12} {'P(flipped)':>12}")
    for p in [0.0, 0.01, 0.05, 0.1, 0.3]:
        nm = NoiseModel()
        if p > 0: nm.add_all_qubit_quantum_error(depolarizing_error(p, 1), ['x'])
        qc = QuantumCircuit(1, 1); qc.x(0); qc.measure(0, 0)
        sim = AerSimulator(noise_model=nm if p > 0 else None)
        counts = sim.run(qc, shots=1000).result().get_counts()
        print(f"{p:>12.2f} {counts.get('1',0)/1000:>12.3f} {counts.get('0',0)/1000:>12.3f}")

def demonstrate_t1_decay():
    print("\n=== T1 Amplitude Damping ===\n")
    t1 = 100e-6
    times = np.linspace(0, 5*t1, 15)
    probs = []
    for t in times:
        gamma = 1 - np.exp(-t / t1)
        nm = NoiseModel()
        nm.add_all_qubit_quantum_error(amplitude_damping_error(gamma), ['id'])
        qc = QuantumCircuit(1, 1); qc.x(0); qc.id(0); qc.measure(0, 0)
        counts = AerSimulator(noise_model=nm).run(qc, shots=1000).result().get_counts()
        probs.append(counts.get('1', 0) / 1000)
    
    plt.figure(figsize=(8, 4))
    plt.plot(times*1e6, probs, 'o-', color='#7c3aed', label='Simulated')
    plt.plot(times*1e6, np.exp(-times/t1), '--', color='#db2777', label='Theory')
    plt.xlabel('Time (μs)'); plt.ylabel('P(|1⟩)')
    plt.title(f'T1 Decay (T1={t1*1e6:.0f}μs)'); plt.legend(); plt.grid(alpha=0.3)
    plt.savefig('day-19/t1_decay.png', dpi=100, bbox_inches='tight'); plt.show()

def demonstrate_phase_damping():
    print("\n=== Phase Damping (T2 Dephasing) ===\n")
    print(f"{'Dephasing γ':>12} {'P(+) X-basis':>15} {'Coherence':>12}")
    for gamma in [0.0, 0.1, 0.3, 0.5, 0.9, 1.0]:
        nm = NoiseModel()
        if gamma > 0: nm.add_all_qubit_quantum_error(phase_damping_error(gamma), ['id'])
        qc = QuantumCircuit(1, 1); qc.h(0); qc.id(0); qc.h(0); qc.measure(0, 0)
        sim = AerSimulator(noise_model=nm if gamma > 0 else None)
        counts = sim.run(qc, shots=1000).result().get_counts()
        p = counts.get('0', 0) / 1000
        print(f"{gamma:>12.1f} {p:>15.3f} {2*p-1:>12.3f}")

def noise_accumulation():
    print("\n=== Noise Accumulation with Depth ===\n")
    p = 0.005
    nm = NoiseModel()
    nm.add_all_qubit_quantum_error(depolarizing_error(p, 1), ['h'])
    noisy = AerSimulator(noise_model=nm)
    print(f"{'Depth':>8} {'Expected':>12} {'Simulated':>12}")
    for depth in [1, 5, 10, 20, 50, 100]:
        qc = QuantumCircuit(1, 1)
        for _ in range(depth): qc.h(0)
        qc.measure(0, 0)
        counts = noisy.run(qc, shots=1000).result().get_counts()
        expected = (1-p)**depth
        sim_val = counts.get('0', 0)/1000 if depth%2==0 else 0.5
        print(f"{depth:>8} {expected:>12.4f} {sim_val:>12.4f}")

if __name__ == "__main__":
    demonstrate_bit_flip_noise()
    demonstrate_t1_decay()
    demonstrate_phase_damping()
    noise_accumulation()
