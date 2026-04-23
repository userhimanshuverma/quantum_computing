# day-13/deutsch_jozsa.py
# Full implementation of the Deutsch-Jozsa algorithm

from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

simulator = AerSimulator()

def constant_oracle(qc, n, value=0):
    """
    Constant oracle: f(x) = value for all x.

    The oracle computes |x⟩|y⟩ → |x⟩|y ⊕ f(x)⟩.

    If value=0: f(x)=0, so y ⊕ 0 = y — ancilla unchanged, no phase kickback.
    If value=1: f(x)=1, so the ancilla is flipped.
      Flipping |−⟩ gives -|−⟩ — a global -1 phase (the phase kickback for constant-1).
    """
    if value == 1:
        qc.x(n)

def balanced_oracle(qc, n):
    """f(x) = parity of x. CNOT from each input qubit to ancilla."""
    for i in range(n):
        qc.cx(i, n)

def deutsch_jozsa(n, oracle_type='balanced', constant_value=0):
    """Build the Deutsch-Jozsa circuit for n input qubits."""
    qc = QuantumCircuit(n + 1, n)
    
    qc.x(n)                          # Ancilla starts in |1⟩
    qc.barrier()
    for i in range(n + 1): qc.h(i)  # H on all qubits
    qc.barrier()
    
    if oracle_type == 'constant':
        constant_oracle(qc, n, constant_value)
    else:
        balanced_oracle(qc, n)
    qc.barrier()
    
    for i in range(n): qc.h(i)      # H on input qubits
    qc.barrier()
    qc.measure(range(n), range(n))
    return qc

def run_and_interpret(n, oracle_type, constant_value=0):
    qc = deutsch_jozsa(n, oracle_type, constant_value)
    counts = simulator.run(qc, shots=1).result().get_counts()
    result = list(counts.keys())[0]
    prediction = 'constant' if all(b == '0' for b in result) else 'balanced'
    return result, prediction, prediction == oracle_type

if __name__ == "__main__":
    print("=== Deutsch-Jozsa Circuit (n=2) ===\n")
    print(deutsch_jozsa(2, 'balanced').draw(output='text'))
    
    print("\n=== Algorithm Tests (n=3) ===\n")
    for oracle, val, desc in [
        ('constant', 0, "f(x)=0 always"),
        ('constant', 1, "f(x)=1 always"),
        ('balanced', 0, "f(x)=parity(x)"),
    ]:
        result, pred, ok = run_and_interpret(3, oracle, val)
        print(f"  {desc}: measured |{result}⟩ → {pred} {'✓' if ok else '✗'}")
    
    print("\n=== Classical vs Quantum ===")
    for n in [3, 10, 50]:
        print(f"  n={n}: classical={2**(n-1)+1:,} queries, quantum=1 query")
