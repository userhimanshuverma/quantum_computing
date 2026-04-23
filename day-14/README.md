# Day 14 — Grover's Algorithm

## What We're Covering Today

Grover's algorithm solves the unstructured search problem with a quadratic speedup over classical search. It's one of the most important quantum algorithms because the problem it solves — finding a needle in a haystack — is genuinely useful.

---

## 1. The Problem

You have an unsorted database of N items. Exactly one item satisfies a condition (the "marked" item). Find it.

**Classical**: On average, check N/2 items. Worst case: N items. Time: O(N).

**Grover's algorithm**: O(√N) queries. For N = 1,000,000: classical needs ~500,000 queries; Grover needs ~1,000.

This is a **quadratic speedup** — not exponential, but still significant for large N.

---

## 2. The Core Idea

Grover's algorithm works by repeatedly amplifying the amplitude of the marked state while suppressing all others.

Think of it geometrically: the quantum state starts as an equal superposition of all N states. The marked state has amplitude 1/√N. We want to rotate the state vector toward the marked state.

Each iteration of Grover's algorithm rotates the state by a fixed angle θ ≈ 2/√N toward the marked state. After approximately π√N/4 iterations, the state is nearly aligned with the marked state, and measuring gives the answer with high probability.

---

## 3. The Two Operations

**Operation 1: Oracle (Phase Flip)**
The oracle marks the target state by flipping its phase:
```
Oracle: |x⟩ → -|x⟩  if x is the target
        |x⟩ →  |x⟩  otherwise
```

**Operation 2: Diffusion (Inversion About Mean)**
The diffusion operator reflects all amplitudes about their average:
```
Diffusion: αᵢ → 2⟨α⟩ - αᵢ
```

Where ⟨α⟩ is the average amplitude.

After the oracle, the target state has a negative amplitude while others are positive. The average drops slightly. Inversion about the mean amplifies the target (which was below average) and suppresses others (which were above average).

---

## 4. Geometric Picture

The state lives in a 2D plane spanned by the target state |t⟩ and the uniform superposition of all non-target states |s'⟩. The initial equal superposition |s⟩ sits at a small angle θ from |s'⟩, where:

```
sin(θ) = 1/√N   →   θ ≈ 1/√N  for large N
```

Each Grover iteration rotates the state by 2θ toward |t⟩. After k iterations the angle from |s'⟩ is (2k+1)θ. We want this to reach π/2 (pointing at |t⟩):

```
(2k+1)θ = π/2
k = (π/2 - θ) / (2θ) ≈ π/(4θ) ≈ π√N/4
```

So the optimal number of iterations is **π√N/4 ≈ 0.785√N**, not √N. Over-iterating rotates past the target and reduces success probability — the state oscillates sinusoidally.

```
Initial state: |s⟩ = (1/√N) Σ |x⟩   (angle θ from |s'⟩)

After oracle: target amplitude flipped → state reflected about |s'⟩

After diffusion: state reflected about |s⟩

Net effect: rotation by 2θ toward |t⟩

After π√N/4 iterations: state ≈ |t⟩
```

---

## 5. The Diffusion Operator

The diffusion operator is:
```
D = 2|s⟩⟨s| - I
```

Where |s⟩ = H⊗ⁿ|0...0⟩ is the equal superposition state.

In circuit form:
```
H⊗ⁿ → Phase flip on |0...0⟩ → H⊗ⁿ
```

The phase flip on |0...0⟩ is implemented with a multi-controlled Z gate.

---

## Key Takeaways

- Grover's algorithm searches N items in O(√N) queries (quadratic speedup)
- It uses amplitude amplification: oracle flips target phase, diffusion amplifies it
- Optimal number of iterations: π√N/4
- Over-iterating reduces success probability (the state rotates past the target)
- Grover's is provably optimal for unstructured search — no quantum algorithm can do better
- Applications: database search, satisfiability problems, optimization

---

## Code: Grover's Algorithm

```python
# day-14/grover.py
# Full implementation of Grover's algorithm

import numpy as np
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.quantum_info import Statevector
import matplotlib.pyplot as plt

simulator = AerSimulator()

def grover_oracle(n_qubits, target):
    """
    Oracle that flips the phase of the target state.
    target: integer representing the target state (e.g., 5 for |101⟩)
    """
    qc = QuantumCircuit(n_qubits)
    
    # Convert target to binary and flip qubits that are 0
    # (so we can use a multi-controlled Z on all-|1⟩ state)
    target_bits = format(target, f'0{n_qubits}b')
    
    for i, bit in enumerate(reversed(target_bits)):
        if bit == '0':
            qc.x(i)
    
    # Multi-controlled Z gate (phase flip on |11...1⟩)
    if n_qubits == 1:
        qc.z(0)
    elif n_qubits == 2:
        qc.cz(0, 1)
    else:
        # Use H-CX-H trick for multi-controlled Z
        qc.h(n_qubits - 1)
        qc.mcx(list(range(n_qubits - 1)), n_qubits - 1)
        qc.h(n_qubits - 1)
    
    # Undo the X flips
    for i, bit in enumerate(reversed(target_bits)):
        if bit == '0':
            qc.x(i)
    
    return qc

def grover_diffusion(n_qubits):
    """
    Diffusion operator: 2|s⟩⟨s| - I
    Reflects amplitudes about their mean.
    Circuit: H⊗n → phase flip on |0...0⟩ → H⊗n
    """
    qc = QuantumCircuit(n_qubits)
    
    # H on all qubits
    for i in range(n_qubits):
        qc.h(i)
    
    # Phase flip on |0...0⟩ (flip all, apply multi-controlled Z, flip back)
    for i in range(n_qubits):
        qc.x(i)
    
    if n_qubits == 1:
        qc.z(0)
    elif n_qubits == 2:
        qc.cz(0, 1)
    else:
        qc.h(n_qubits - 1)
        qc.mcx(list(range(n_qubits - 1)), n_qubits - 1)
        qc.h(n_qubits - 1)
    
    for i in range(n_qubits):
        qc.x(i)
    
    # H on all qubits
    for i in range(n_qubits):
        qc.h(i)
    
    return qc

def grover_circuit(n_qubits, target, n_iterations=None):
    """
    Build the full Grover's algorithm circuit.
    """
    if n_iterations is None:
        # Optimal number of iterations
        n_iterations = max(1, round(np.pi / 4 * np.sqrt(2**n_qubits)))
    
    qc = QuantumCircuit(n_qubits, n_qubits)
    
    # Step 1: Initialize equal superposition
    for i in range(n_qubits):
        qc.h(i)
    qc.barrier()
    
    # Step 2: Grover iterations
    oracle = grover_oracle(n_qubits, target)
    diffusion = grover_diffusion(n_qubits)
    
    for _ in range(n_iterations):
        qc.compose(oracle, inplace=True)
        qc.compose(diffusion, inplace=True)
        qc.barrier()
    
    # Step 3: Measure
    qc.measure_all()
    
    return qc, n_iterations

def run_grover(n_qubits, target, shots=1000):
    """Run Grover's algorithm and return results."""
    qc, n_iter = grover_circuit(n_qubits, target)
    counts = simulator.run(qc, shots=shots).result().get_counts()
    
    target_str = format(target, f'0{n_qubits}b')
    target_count = counts.get(target_str, 0)
    success_rate = target_count / shots
    
    return counts, n_iter, success_rate

def demonstrate_grover():
    print("=== Grover's Algorithm Demo ===\n")
    
    test_cases = [
        (2, 3, "2 qubits, target=|11⟩"),
        (3, 5, "3 qubits, target=|101⟩"),
        (4, 9, "4 qubits, target=|1001⟩"),
    ]
    
    for n, target, desc in test_cases:
        counts, n_iter, success = run_grover(n, target)
        target_str = format(target, f'0{n}b')
        print(f"{desc}")
        print(f"  Iterations: {n_iter} (optimal: π√{2**n}/4 ≈ {np.pi/4*np.sqrt(2**n):.1f})")
        print(f"  Success rate: {success*100:.1f}%")
        print(f"  Top results: {dict(sorted(counts.items(), key=lambda x: -x[1])[:3])}")
        print()

def amplitude_evolution(n_qubits=3, target=5):
    """
    Track how the target state's amplitude grows with each iteration.
    """
    print(f"=== Amplitude Evolution (n={n_qubits}, target={target}) ===\n")
    
    N = 2**n_qubits
    optimal_iters = int(np.pi / 4 * np.sqrt(N))
    
    amplitudes = []
    
    for n_iter in range(optimal_iters + 3):
        qc = QuantumCircuit(n_qubits)
        for i in range(n_qubits):
            qc.h(i)
        
        oracle = grover_oracle(n_qubits, target)
        diffusion = grover_diffusion(n_qubits)
        
        for _ in range(n_iter):
            qc.compose(oracle, inplace=True)
            qc.compose(diffusion, inplace=True)
        
        sv = Statevector.from_instruction(qc)
        target_amplitude = abs(sv.data[target])**2
        amplitudes.append(target_amplitude)
        print(f"  Iteration {n_iter}: P(target) = {target_amplitude:.4f} ({target_amplitude*100:.1f}%)")
    
    # Plot
    plt.figure(figsize=(10, 5))
    plt.plot(range(len(amplitudes)), amplitudes, 'o-', color='#7c3aed', linewidth=2)
    plt.axvline(x=optimal_iters, color='#db2777', linestyle='--', label=f'Optimal ({optimal_iters} iters)')
    plt.axhline(y=1/N, color='gray', linestyle=':', label=f'Initial (1/N = {1/N:.3f})')
    plt.xlabel('Number of Grover Iterations')
    plt.ylabel('Probability of Target State')
    plt.title(f"Grover's Algorithm: Amplitude Amplification (N={N})")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.savefig('day-14/grover_amplitude.png', dpi=100, bbox_inches='tight')
    plt.show()
    print(f"\nPlot saved: day-14/grover_amplitude.png")

if __name__ == "__main__":
    demonstrate_grover()
    amplitude_evolution(3, 5)
    
    print("\n=== Classical vs Quantum Comparison ===")
    for n in [4, 8, 10, 20]:
        N = 2**n
        classical = N // 2
        quantum = int(np.pi / 4 * np.sqrt(N))
        print(f"  N={N:8,}: classical={classical:8,}, quantum={quantum:5}, speedup={classical/quantum:.0f}x")
```

**To run:**
```bash
python day-14/grover.py
```

---

## Interactive Simulation

Open `day-14/index.html` to see Grover's amplitude amplification animated step by step.

---

## Summary

Grover's algorithm achieves a quadratic speedup for unstructured search using amplitude amplification. The oracle marks the target with a phase flip; the diffusion operator amplifies it. After π√N/4 iterations, the target state has near-unit probability. This is provably optimal — no quantum algorithm can search faster. The technique of amplitude amplification generalizes to many other problems.
