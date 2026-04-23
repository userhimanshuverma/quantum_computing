# day-10/interference.py
# Demonstrating quantum interference

import numpy as np
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.quantum_info import Statevector
import matplotlib.pyplot as plt

simulator = AerSimulator()

def double_hadamard_interference():
    print("=== Double Hadamard Interference ===\n")
    qc1 = QuantumCircuit(1); qc1.h(0)
    qc2 = QuantumCircuit(1); qc2.h(0); qc2.h(0)
    print(f"After H:  {Statevector.from_instruction(qc1).data.round(4)}")
    print(f"After HH: {Statevector.from_instruction(qc2).data.round(4)}")
    print("→ |1⟩ cancelled (destructive), |0⟩ reinforced (constructive)")

def phase_interference_demo():
    print("\n=== Phase Interference ===\n")
    for label, prep in [
        ("|+⟩", lambda qc: qc.h(0)),
        ("|−⟩", lambda qc: (qc.x(0), qc.h(0))),
    ]:
        qc = QuantumCircuit(1, 1)
        prep(qc)
        before = Statevector.from_instruction(qc).data.round(3)
        qc.h(0)
        after = Statevector.from_instruction(qc).data.round(3)
        qc.measure(0, 0)
        counts = simulator.run(qc, shots=1000).result().get_counts()
        print(f"{label}: before H={before}, after H={after}, measured={dict(sorted(counts.items()))}")

def multi_path_interference():
    print("\n=== Multi-Path Interference ===\n")
    qc = QuantumCircuit(2, 2)
    qc.h(0); qc.h(1); qc.cx(0,1); qc.h(0); qc.h(1); qc.measure_all()
    counts = simulator.run(qc, shots=1000).result().get_counts()
    print("H⊗H → CNOT → H⊗H:")
    for s, c in sorted(counts.items()): print(f"  |{s}⟩: {c} ({c/10:.1f}%)")

def visualize_interference():
    fig, axes = plt.subplots(1, 3, figsize=(12, 4))
    fig.suptitle("Quantum Interference — Amplitudes", fontsize=14)
    data = [
        ("After H|0⟩", [1/np.sqrt(2), 1/np.sqrt(2)]),
        ("After H|1⟩", [1/np.sqrt(2), -1/np.sqrt(2)]),
        ("H(H|0⟩) = |0⟩", [1.0, 0.0]),
    ]
    for ax, (label, amps) in zip(axes, data):
        colors = ['#4f46e5' if a >= 0 else '#db2777' for a in amps]
        ax.bar(['|0⟩', '|1⟩'], amps, color=colors, edgecolor='white')
        ax.set_ylim(-1.1, 1.1); ax.axhline(0, color='white', lw=0.5)
        ax.set_title(label, fontsize=9); ax.set_ylabel("Amplitude")
    plt.tight_layout()
    plt.savefig('day-10/interference_plot.png', dpi=100, bbox_inches='tight')
    plt.show()

if __name__ == "__main__":
    double_hadamard_interference()
    phase_interference_demo()
    multi_path_interference()
    visualize_interference()
