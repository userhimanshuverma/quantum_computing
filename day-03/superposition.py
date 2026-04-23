# day-03/superposition.py
# Creating and measuring superposition states using Qiskit

from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt

def single_qubit_superposition():
    qc = QuantumCircuit(1, 1)
    qc.h(0)           # Hadamard: |0⟩ → (1/√2)(|0⟩ + |1⟩)
    qc.measure(0, 0)
    
    print("Circuit:")
    print(qc.draw(output='text'))
    
    simulator = AerSimulator()
    job = simulator.run(qc, shots=1000)
    counts = job.result().get_counts()
    
    print(f"\nResults from 1000 measurements:")
    for state, count in sorted(counts.items()):
        print(f"  |{state}⟩: {count} times ({count/10:.1f}%)")
    return qc, counts


def phase_difference_demo():
    print("\n=== Phase Difference Demo ===")
    simulator = AerSimulator()
    
    # H once: 50/50
    qc1 = QuantumCircuit(1, 1)
    qc1.h(0)
    qc1.measure(0, 0)
    
    # H twice: returns to |0⟩ (constructive interference)
    qc2 = QuantumCircuit(1, 1)
    qc2.h(0)
    qc2.h(0)
    qc2.measure(0, 0)
    
    # X then H twice: returns to |1⟩
    qc3 = QuantumCircuit(1, 1)
    qc3.x(0)
    qc3.h(0)
    qc3.h(0)
    qc3.measure(0, 0)
    
    for label, qc in [("H|0⟩ measured directly (50/50 expected)", qc1),
                       ("H|0⟩ then H again (100% |0⟩ expected)", qc2),
                       ("H|1⟩ then H again (100% |1⟩ expected)", qc3)]:
        job = simulator.run(qc, shots=1000)
        counts = job.result().get_counts()
        print(f"\n{label}:")
        for state, count in sorted(counts.items()):
            print(f"  |{state}⟩: {count} times ({count/10:.1f}%)")


def multi_qubit_superposition():
    print("\n=== 2-Qubit Superposition ===")
    qc = QuantumCircuit(2, 2)
    qc.h(0)
    qc.h(1)
    qc.measure([0, 1], [0, 1])
    
    print("Circuit:")
    print(qc.draw(output='text'))
    
    simulator = AerSimulator()
    job = simulator.run(qc, shots=1000)
    counts = job.result().get_counts()
    
    print(f"\nResults (should be ~25% each):")
    for state, count in sorted(counts.items()):
        print(f"  |{state}⟩: {count} times ({count/10:.1f}%)")
    
    plot_histogram(counts, title="2-Qubit Superposition")
    plt.savefig('day-03/superposition_histogram.png', dpi=100, bbox_inches='tight')
    plt.show()


if __name__ == "__main__":
    print("=== Single Qubit Superposition ===")
    single_qubit_superposition()
    phase_difference_demo()
    multi_qubit_superposition()
