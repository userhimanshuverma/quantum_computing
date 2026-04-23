# day-09/circuits.py
# Building and analyzing quantum circuits in Qiskit

from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

simulator = AerSimulator()

def bell_state_circuit():
    print("=== Bell State Circuit ===\n")
    qc = QuantumCircuit(2, 2)
    qc.h(0); qc.cx(0, 1); qc.measure([0,1],[0,1])
    print(qc.draw(output='text'))
    print(f"\nDepth: {qc.depth()}, Gates: {qc.count_ops()}")
    counts = simulator.run(qc, shots=1000).result().get_counts()
    print(f"Results: {dict(sorted(counts.items()))}")

def ghz_state_circuit(n=3):
    print(f"\n=== {n}-Qubit GHZ State ===\n")
    qc = QuantumCircuit(n, n)
    qc.h(0)
    for i in range(1, n): qc.cx(0, i)
    qc.measure_all()
    print(qc.draw(output='text'))
    counts = simulator.run(qc, shots=1000).result().get_counts()
    print(f"\nResults (only all-0 and all-1 expected):")
    for state, count in sorted(counts.items()):
        print(f"  |{state}⟩: {count} ({count/10:.1f}%)")

def quantum_teleportation():
    print("\n=== Quantum Teleportation ===\n")
    qc = QuantumCircuit(3, 3)
    qc.h(0)                    # Prepare Alice's qubit in |+⟩
    qc.barrier()
    qc.h(1); qc.cx(1, 2)      # Create Bell pair (Alice q1, Bob q2)
    qc.barrier()
    qc.cx(0, 1); qc.h(0)      # Alice's Bell measurement
    qc.barrier()
    qc.measure(0, 0); qc.measure(1, 1)
    qc.barrier()
    with qc.if_test((1, 1)): qc.x(2)   # Bob corrects based on Alice's bits
    with qc.if_test((0, 1)): qc.z(2)
    qc.measure(2, 2)
    
    print(qc.draw(output='text'))
    counts = simulator.run(qc, shots=1000).result().get_counts()
    bob_0 = sum(v for k, v in counts.items() if k[0] == '0')
    bob_1 = sum(v for k, v in counts.items() if k[0] == '1')
    print(f"\nBob's qubit (teleported |+⟩, expect ~50/50):")
    print(f"  |0⟩: {bob_0/10:.1f}%  |1⟩: {bob_1/10:.1f}%")

if __name__ == "__main__":
    bell_state_circuit()
    ghz_state_circuit(3)
    quantum_teleportation()
