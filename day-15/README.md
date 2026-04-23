# Day 15 — Quantum Fourier Transform

## What We're Covering Today

The Quantum Fourier Transform (QFT) is the quantum analog of the classical Discrete Fourier Transform (DFT). It's a key subroutine in Shor's algorithm and quantum phase estimation. Understanding it deeply will make Shor's algorithm (Day 16) click.

---

## 1. What the Fourier Transform Does

The classical Discrete Fourier Transform converts a sequence of numbers from the "time domain" to the "frequency domain." It reveals the periodic structure hidden in data.

For a sequence x₀, x₁, ..., x_{N-1}, the DFT produces:
```
Xₖ = Σⱼ xⱼ · e^(2πijk/N)
```

The QFT does the same thing, but on quantum amplitudes:
```
QFT|j⟩ = (1/√N) Σₖ e^(2πijk/N) |k⟩
```

It transforms a quantum state from the computational basis to the Fourier basis.

---

## 2. Why It's Exponentially Faster (With an Important Caveat)

The classical FFT computes the DFT of N numbers in O(N log N) operations.

The QFT acts on n qubits (N = 2^n) and requires only O(n²) gates — exponentially fewer than the classical FFT.

**But there's a critical caveat**: you can't directly read out the Fourier coefficients. Measuring the QFT output gives you one sample from the Fourier distribution — just one of the N output values, chosen randomly according to the output probabilities. To reconstruct all N Fourier coefficients classically, you'd need O(N) measurements, eliminating the speedup.

The QFT is therefore not useful as a standalone algorithm. Its power comes from being a *subroutine* inside larger algorithms (Shor's, phase estimation) where you only need to extract a specific piece of information from the Fourier domain — not all of it.

---

## 3. The QFT Circuit

For n qubits, the QFT circuit uses:
- n Hadamard gates
- n(n-1)/2 controlled phase rotation gates (Rₖ)
- SWAP gates to reverse qubit order

The controlled phase rotation Rₖ applies a phase of e^(2πi/2^k):
```
Rₖ = [1    0        ]
     [0    e^(2πi/2^k)]
```

### Circuit for 3 qubits:
```
q0: ──[H]──[R2]──[R3]──────────────────[SWAP]──
           │     │                      │
q1: ───────●─────│────[H]──[R2]─────────│──────
                 │         │            │
q2: ─────────────●─────────●────[H]────[SWAP]──
```

---

## 4. The Key Property: Period Finding

The QFT is powerful because it can detect periodicity. If a quantum state has period r (meaning the amplitudes repeat every r states), the QFT concentrates amplitude on multiples of N/r.

This is exactly what Shor's algorithm needs: find the period of the function f(x) = aˣ mod N.

---

## 5. Inverse QFT

The inverse QFT (QFT†) is just the QFT circuit run in reverse with conjugated phases. It's used in quantum phase estimation to extract phase information.

---

## Key Takeaways

- QFT transforms quantum amplitudes from computational to Fourier basis
- Requires O(n²) gates for n qubits — exponentially fewer than classical FFT
- Cannot directly read out Fourier coefficients — only useful as a subroutine
- Detects periodicity in quantum states — key for Shor's algorithm
- The inverse QFT extracts phase information in quantum phase estimation

---

## Code: QFT Implementation

```python
# day-15/qft.py
# Quantum Fourier Transform implementation

import numpy as np
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.quantum_info import Statevector, Operator
import matplotlib.pyplot as plt

simulator = AerSimulator()

def qft_circuit(n_qubits):
    """
    Build the QFT circuit for n qubits.
    Uses Hadamard + controlled phase rotations + SWAP.
    """
    qc = QuantumCircuit(n_qubits)
    
    for j in range(n_qubits):
        # Hadamard on qubit j
        qc.h(j)
        
        # Controlled phase rotations
        for k in range(j + 1, n_qubits):
            # Phase rotation by 2π/2^(k-j+1)
            angle = 2 * np.pi / (2 ** (k - j + 1))
            qc.cp(angle, k, j)   # controlled-phase: control=k, target=j
    
    # Reverse qubit order with SWAP gates
    for i in range(n_qubits // 2):
        qc.swap(i, n_qubits - 1 - i)
    
    return qc

def inverse_qft_circuit(n_qubits):
    """Inverse QFT = QFT circuit reversed with conjugated phases."""
    qc = qft_circuit(n_qubits)
    return qc.inverse()

def verify_qft_correctness(n_qubits=3):
    """
    Verify QFT by checking it matches the classical DFT matrix.
    """
    print(f"=== QFT Verification (n={n_qubits}) ===\n")
    
    N = 2**n_qubits
    
    # Build QFT unitary matrix
    qc = qft_circuit(n_qubits)
    qft_matrix = Operator(qc).data
    
    # Build classical DFT matrix
    dft_matrix = np.zeros((N, N), dtype=complex)
    for j in range(N):
        for k in range(N):
            dft_matrix[j, k] = np.exp(2j * np.pi * j * k / N) / np.sqrt(N)
    
    # Compare (up to qubit ordering conventions)
    match = np.allclose(np.abs(qft_matrix), np.abs(dft_matrix))
    print(f"QFT matrix matches DFT matrix (magnitudes): {match}")
    print(f"\nQFT matrix (first 4x4 block):")
    print(np.round(qft_matrix[:4, :4], 3))

def qft_period_detection():
    """
    Show how QFT detects periodicity.
    Create a state with period r and apply QFT.
    """
    print("\n=== QFT Period Detection ===\n")
    
    n = 4  # 4 qubits, N=16
    N = 2**n
    
    # Create a state with period r=4: |0⟩ + |4⟩ + |8⟩ + |12⟩ (normalized)
    r = 4
    state = np.zeros(N, dtype=complex)
    for k in range(0, N, r):
        state[k] = 1.0
    state /= np.linalg.norm(state)
    
    print(f"Input state (period r={r}):")
    print(f"  Non-zero amplitudes at: {[i for i in range(N) if abs(state[i]) > 0.01]}")
    
    # Apply QFT
    qc = QuantumCircuit(n)
    qc.initialize(state)
    qc.compose(qft_circuit(n), inplace=True)
    
    sv = Statevector.from_instruction(qc)
    probs = np.abs(sv.data)**2
    
    print(f"\nAfter QFT (non-zero probabilities):")
    for i, p in enumerate(probs):
        if p > 0.01:
            print(f"  |{i}⟩: {p:.4f} ({p*100:.1f}%)")
    
    print(f"\nQFT concentrates amplitude at multiples of N/r = {N//r}")
    print(f"This reveals the period r = N / (spacing) = {N} / {N//r} = {r}")

def qft_on_basis_states():
    """Show QFT output for each computational basis state."""
    print("\n=== QFT on Basis States (n=2) ===\n")
    
    n = 2
    N = 2**n
    qc_qft = qft_circuit(n)
    
    for j in range(N):
        # Prepare |j⟩
        qc = QuantumCircuit(n)
        # Encode j in binary
        for bit_pos, bit in enumerate(format(j, f'0{n}b')):
            if bit == '1':
                qc.x(n - 1 - bit_pos)
        qc.compose(qc_qft, inplace=True)
        
        sv = Statevector.from_instruction(qc)
        print(f"QFT|{j}⟩ = {sv.data.round(3)}")

if __name__ == "__main__":
    print("=== QFT Circuit (n=3) ===\n")
    qc = qft_circuit(3)
    print(qc.draw(output='text'))
    print(f"\nGate count: {qc.count_ops()}")
    print(f"Circuit depth: {qc.depth()}")
    
    verify_qft_correctness(3)
    qft_period_detection()
    qft_on_basis_states()
```

**To run:**
```bash
python day-15/qft.py
```

---

## Summary

The QFT is a quantum subroutine that transforms quantum amplitudes into the Fourier domain using O(n²) gates — exponentially fewer than the classical FFT. Its key power is period detection: a periodic quantum state, after QFT, concentrates amplitude at frequencies corresponding to the period. This is the mathematical heart of Shor's algorithm, which we'll explore tomorrow.
