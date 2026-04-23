# day-20/error_correction.py
# 3-qubit bit flip code demonstration

from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
import numpy as np

simulator = AerSimulator()

def encode_bit_flip(qc, q0, q1, q2):
    """Encode qubit q0 into q0,q1,q2: |0⟩→|000⟩, |1⟩→|111⟩"""
    qc.cx(q0, q1)
    qc.cx(q0, q2)

def three_qubit_bit_flip_demo():
    print("=== 3-Qubit Bit Flip Code ===\n")
    
    for init, err_q in [('0', None), ('0', 0), ('0', 1), ('0', 2), ('1', 1)]:
        # 5 qubits: 0,1,2=data; 3,4=syndrome ancillas; 3 classical bits
        qc = QuantumCircuit(5, 3)
        
        if init == '1': qc.x(0)
        encode_bit_flip(qc, 0, 1, 2)
        qc.barrier()
        
        if err_q is not None: qc.x(err_q)
        qc.barrier()
        
        # Syndrome measurement
        qc.cx(0, 3); qc.cx(1, 3)   # Z0Z1
        qc.cx(1, 4); qc.cx(2, 4)   # Z1Z2
        qc.measure(3, 0); qc.measure(4, 1)
        qc.barrier()
        
        # Classically controlled correction
        with qc.if_test((qc.cregs[0][0], 1)):
            with qc.if_test((qc.cregs[0][1], 0)):
                qc.x(0)
        with qc.if_test((qc.cregs[0][0], 1)):
            with qc.if_test((qc.cregs[0][1], 1)):
                qc.x(1)
        with qc.if_test((qc.cregs[0][0], 0)):
            with qc.if_test((qc.cregs[0][1], 1)):
                qc.x(2)
        
        qc.measure(0, 2)
        counts = simulator.run(qc, shots=1000).result().get_counts()
        
        l0 = sum(v for k, v in counts.items() if k[0] == '0')
        l1 = sum(v for k, v in counts.items() if k[0] == '1')
        err_str = f"error q{err_q}" if err_q is not None else "no error"
        ok = (l0 > l1) == (init == '0')
        print(f"|{init}⟩ + {err_str}: |0⟩={l0/10:.0f}% |1⟩={l1/10:.0f}% {'✓' if ok else '✗'}")

def compare_with_without_qec():
    print("\n=== QEC vs No QEC Error Rates ===\n")
    print(f"{'p':>8} {'No QEC':>10} {'3-qubit QEC':>14} {'Improvement':>14}")
    for p in [0.001, 0.005, 0.01, 0.05, 0.1]:
        qec = 3*p**2*(1-p) + p**3
        print(f"{p:>8.3f} {p:>10.4f} {qec:>14.6f} {p/qec:>13.1f}x")

if __name__ == "__main__":
    three_qubit_bit_flip_demo()
    compare_with_without_qec()
    print("\nSurface code threshold ~1% — current hardware ~0.1-0.5%")
    print("Need ~1000 physical qubits per logical qubit")
