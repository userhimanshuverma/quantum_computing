# projects/basic_circuit_simulator/simulator.py
# A minimal quantum circuit simulator built from scratch
# This shows you what Qiskit does under the hood

import numpy as np
from typing import List, Tuple, Optional

class QuantumState:
    """Represents an n-qubit quantum state as a statevector."""
    
    def __init__(self, n_qubits: int):
        self.n = n_qubits
        self.dim = 2**n_qubits
        # Initialize to |0...0⟩
        self.amplitudes = np.zeros(self.dim, dtype=complex)
        self.amplitudes[0] = 1.0
    
    def apply_gate(self, gate: np.ndarray, qubit: int):
        """Apply a single-qubit gate to the specified qubit."""
        assert gate.shape == (2, 2), "Single-qubit gate must be 2x2"
        step = 1 << (self.n - 1 - qubit)
        new_amps = self.amplitudes.copy()
        for i in range(self.dim):
            if i & step: continue
            j = i | step
            a, b = self.amplitudes[i], self.amplitudes[j]
            new_amps[i] = gate[0,0]*a + gate[0,1]*b
            new_amps[j] = gate[1,0]*a + gate[1,1]*b
        self.amplitudes = new_amps
    
    def apply_cnot(self, control: int, target: int):
        """Apply CNOT gate."""
        ctrl_bit = 1 << (self.n - 1 - control)
        targ_bit = 1 << (self.n - 1 - target)
        new_amps = self.amplitudes.copy()
        for i in range(self.dim):
            if not (i & ctrl_bit): continue
            j = i ^ targ_bit
            if i < j:
                new_amps[i], new_amps[j] = self.amplitudes[j], self.amplitudes[i]
        self.amplitudes = new_amps
    
    def measure(self, qubit: int) -> int:
        """Measure a single qubit, collapse state."""
        bit = 1 << (self.n - 1 - qubit)
        p1 = sum(abs(self.amplitudes[i])**2 for i in range(self.dim) if i & bit)
        outcome = 1 if np.random.random() < p1 else 0
        # Collapse
        for i in range(self.dim):
            if bool(i & bit) != bool(outcome):
                self.amplitudes[i] = 0.0
        # Renormalize
        norm = np.linalg.norm(self.amplitudes)
        if norm > 0: self.amplitudes /= norm
        return outcome
    
    def measure_all(self) -> str:
        """Measure all qubits, return binary string."""
        probs = np.abs(self.amplitudes)**2
        outcome = np.random.choice(self.dim, p=probs)
        result = format(outcome, f'0{self.n}b')
        # Collapse to measured state
        self.amplitudes = np.zeros(self.dim, dtype=complex)
        self.amplitudes[outcome] = 1.0
        return result
    
    def probabilities(self) -> dict:
        return {format(i, f'0{self.n}b'): abs(self.amplitudes[i])**2
                for i in range(self.dim) if abs(self.amplitudes[i]) > 1e-10}
    
    def __str__(self):
        lines = [f"Quantum state ({self.n} qubits):"]
        for i, amp in enumerate(self.amplitudes):
            if abs(amp) > 1e-10:
                state = format(i, f'0{self.n}b')
                lines.append(f"  {amp:.4f} |{state}⟩  (P={abs(amp)**2:.4f})")
        return '\n'.join(lines)


# Gate matrices
H = np.array([[1,1],[1,-1]], dtype=complex) / np.sqrt(2)
X = np.array([[0,1],[1,0]], dtype=complex)
Y = np.array([[0,-1j],[1j,0]], dtype=complex)
Z = np.array([[1,0],[0,-1]], dtype=complex)
S = np.array([[1,0],[0,1j]], dtype=complex)
T = np.array([[1,0],[0,np.exp(1j*np.pi/4)]], dtype=complex)
I = np.eye(2, dtype=complex)


class QuantumCircuit:
    """Simple quantum circuit that records and executes operations."""
    
    def __init__(self, n_qubits: int):
        self.n = n_qubits
        self.ops: List[Tuple] = []
    
    def h(self, q): self.ops.append(('gate', H, q)); return self
    def x(self, q): self.ops.append(('gate', X, q)); return self
    def y(self, q): self.ops.append(('gate', Y, q)); return self
    def z(self, q): self.ops.append(('gate', Z, q)); return self
    def s(self, q): self.ops.append(('gate', S, q)); return self
    def t(self, q): self.ops.append(('gate', T, q)); return self
    def cx(self, ctrl, targ): self.ops.append(('cnot', ctrl, targ)); return self
    
    def run(self, shots: int = 1) -> dict:
        counts = {}
        for _ in range(shots):
            state = QuantumState(self.n)
            for op in self.ops:
                if op[0] == 'gate':
                    state.apply_gate(op[1], op[2])
                elif op[0] == 'cnot':
                    state.apply_cnot(op[1], op[2])
            result = state.measure_all()
            counts[result] = counts.get(result, 0) + 1
        return counts
    
    def statevector(self) -> QuantumState:
        state = QuantumState(self.n)
        for op in self.ops:
            if op[0] == 'gate': state.apply_gate(op[1], op[2])
            elif op[0] == 'cnot': state.apply_cnot(op[1], op[2])
        return state


def demo():
    print("=== Custom Quantum Circuit Simulator ===\n")
    
    # Bell state
    print("Bell State:")
    qc = QuantumCircuit(2)
    qc.h(0).cx(0, 1)
    sv = qc.statevector()
    print(sv)
    counts = qc.run(shots=1000)
    print(f"Measurements: {dict(sorted(counts.items()))}\n")
    
    # Superposition
    print("3-qubit equal superposition:")
    qc2 = QuantumCircuit(3)
    qc2.h(0).h(1).h(2)
    counts2 = qc2.run(shots=1000)
    print(f"Measurements: {dict(sorted(counts2.items()))}\n")
    
    # Deutsch-Jozsa (n=2, balanced oracle)
    print("Deutsch-Jozsa (n=2, balanced):")
    qc3 = QuantumCircuit(3)  # 2 input + 1 ancilla
    qc3.x(2)                  # ancilla |1⟩
    qc3.h(0).h(1).h(2)        # H all
    qc3.cx(0, 2).cx(1, 2)     # balanced oracle (parity)
    qc3.h(0).h(1)              # H input qubits
    sv3 = qc3.statevector()
    print(sv3)
    print("Input qubits non-zero → balanced function ✓")

if __name__ == "__main__":
    demo()
