# day-05/measurement.py
# Exploring quantum measurement in different bases

from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
import numpy as np

simulator = AerSimulator()

def measure_in_z_basis(state_prep_circuit, shots=1000):
    qc = state_prep_circuit.copy()
    qc.measure_all()
    return simulator.run(qc, shots=shots).result().get_counts()

def measure_in_x_basis(state_prep_circuit, shots=1000):
    """Apply H before measuring to rotate into X basis."""
    qc = state_prep_circuit.copy()
    qc.h(0)
    qc.measure_all()
    return simulator.run(qc, shots=shots).result().get_counts()

def demonstrate_basis_dependence():
    print("=== Basis Dependence of Measurement ===\n")
    
    qc_plus = QuantumCircuit(1)
    qc_plus.h(0)
    
    print("State: |+⟩ = (1/√2)(|0⟩ + |1⟩)")
    z = measure_in_z_basis(qc_plus)
    print(f"\nZ basis (expect 50/50): {dict(sorted(z.items()))}")
    x = measure_in_x_basis(qc_plus)
    print(f"X basis (expect 100% '0'): {dict(sorted(x.items()))}")
    
    qc_minus = QuantumCircuit(1)
    qc_minus.x(0); qc_minus.h(0)
    
    print("\nState: |−⟩ = (1/√2)(|0⟩ - |1⟩)")
    z2 = measure_in_z_basis(qc_minus)
    print(f"Z basis (expect 50/50): {dict(sorted(z2.items()))}")
    x2 = measure_in_x_basis(qc_minus)
    print(f"X basis (expect 100% '1'): {dict(sorted(x2.items()))}")

def demonstrate_state_tomography():
    print("\n=== Simplified Quantum State Tomography ===\n")
    theta = np.pi / 3
    shots = 2000
    
    def prep():
        qc = QuantumCircuit(1)
        qc.ry(theta, 0)
        return qc
    
    z = measure_in_z_basis(prep(), shots)
    x = measure_in_x_basis(prep(), shots)
    
    p0_z = z.get('0', 0) / shots
    estimated_theta = 2 * np.arccos(np.sqrt(p0_z))
    
    print(f"True θ: {np.degrees(theta):.1f}°")
    print(f"Estimated θ from {shots} Z-basis measurements: {np.degrees(estimated_theta):.1f}°")
    print(f"Z counts: {dict(sorted(z.items()))}")
    print(f"X counts: {dict(sorted(x.items()))}")

def demonstrate_measurement_disturbance():
    print("\n=== Measurement Destroys Superposition ===\n")
    
    # H then H — no measurement — should return to |0⟩
    qc1 = QuantumCircuit(1, 1)
    qc1.h(0); qc1.h(0); qc1.measure(0, 0)
    c1 = simulator.run(qc1, shots=1000).result().get_counts()
    print(f"H → H (no measurement): {dict(sorted(c1.items()))} (expect 100% '0')")
    
    # H → measure → H — measurement collapses state
    qc2 = QuantumCircuit(1, 2)
    qc2.h(0); qc2.measure(0, 0); qc2.h(0); qc2.measure(0, 1)
    c2 = simulator.run(qc2, shots=1000).result().get_counts()
    final_0 = sum(v for k, v in c2.items() if k[0] == '0')
    final_1 = sum(v for k, v in c2.items() if k[0] == '1')
    print(f"H → Measure → H: |0⟩={final_0/10:.1f}%, |1⟩={final_1/10:.1f}% (expect 50/50)")

if __name__ == "__main__":
    demonstrate_basis_dependence()
    demonstrate_state_tomography()
    demonstrate_measurement_disturbance()
