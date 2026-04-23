# day-12/qiskit_intro.py
# Comprehensive Qiskit introduction

import numpy as np
from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import AerSimulator
from qiskit.quantum_info import Statevector, DensityMatrix
from qiskit.circuit import Parameter

simulator = AerSimulator()

def basic_circuit_demo():
    print("=== Basic Circuit Demo ===\n")
    qr = QuantumRegister(2, 'q')
    cr = ClassicalRegister(2, 'c')
    qc = QuantumCircuit(qr, cr)
    qc.h(qr[0]); qc.cx(qr[0], qr[1]); qc.measure(qr, cr)
    print(qc.draw(output='text'))
    print(f"\nDepth: {qc.depth()}, Gates: {qc.count_ops()}")
    counts = simulator.run(qc, shots=1000).result().get_counts()
    print(f"Results: {dict(sorted(counts.items()))}")

def statevector_analysis():
    print("\n=== Statevector Analysis ===\n")
    qc = QuantumCircuit(2)
    qc.h(0); qc.cx(0, 1)
    sv = Statevector.from_instruction(qc)
    print(f"State vector: {sv.data.round(4)}")
    for state, prob in sorted(sv.probabilities_dict().items()):
        print(f"  |{state}⟩: {prob*100:.2f}%")

def transpilation_demo():
    print("\n=== Transpilation Demo ===\n")
    qc = QuantumCircuit(2)
    qc.h(0); qc.h(0)   # redundant
    qc.x(1); qc.x(1)   # redundant
    qc.cx(0, 1)
    print(f"Original: depth={qc.depth()}, gates={qc.count_ops()}")
    t = transpile(qc, simulator, optimization_level=3)
    print(f"Transpiled: depth={t.depth()}, gates={t.count_ops()}")

def noise_free_vs_noisy():
    print("\n=== Ideal vs Noisy Simulation ===\n")
    from qiskit_aer.noise import NoiseModel, depolarizing_error
    
    qc = QuantumCircuit(2, 2)
    qc.h(0); qc.cx(0, 1); qc.measure_all()
    
    ideal = simulator.run(qc, shots=1000).result().get_counts()
    
    nm = NoiseModel()
    nm.add_all_qubit_quantum_error(depolarizing_error(0.01, 1), ['h', 'x'])
    nm.add_all_qubit_quantum_error(depolarizing_error(0.02, 2), ['cx'])
    noisy = AerSimulator(noise_model=nm).run(qc, shots=1000).result().get_counts()
    
    print("Ideal:", dict(sorted(ideal.items())))
    print("Noisy:", dict(sorted(noisy.items())))

def parameter_circuits():
    print("\n=== Parameterized Circuits ===\n")
    theta = Parameter('θ')
    qc = QuantumCircuit(1, 1)
    qc.ry(theta, 0); qc.measure(0, 0)
    
    for angle in [0, np.pi/4, np.pi/2, np.pi]:
        bound = qc.assign_parameters({theta: angle})
        counts = simulator.run(bound, shots=1000).result().get_counts()
        p1 = counts.get('1', 0) / 1000
        print(f"  θ={np.degrees(angle):.0f}°: P(1)={p1:.3f}")

if __name__ == "__main__":
    basic_circuit_demo()
    statevector_analysis()
    transpilation_demo()
    noise_free_vs_noisy()
    parameter_circuits()
