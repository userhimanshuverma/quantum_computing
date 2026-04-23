# Day 21 — Final Project: Putting It All Together

## What We're Covering Today

Congratulations on reaching Day 21. Today we build a complete quantum computing project that integrates everything you've learned: superposition, entanglement, interference, quantum gates, circuits, and a real algorithm. We'll build a complete Grover's search application with visualization, noise analysis, and a reflection on the full journey.

---

## 1. The Final Project: Quantum Search Engine

We'll build a complete quantum search application that:
1. Encodes a small "database" as quantum states
2. Uses Grover's algorithm to find a target
3. Compares ideal vs noisy performance
4. Visualizes the amplitude amplification process
5. Benchmarks against classical search

This integrates: qubits, superposition, quantum gates, circuits, interference, Grover's algorithm, noise modeling, and measurement.

---

## 2. What You've Learned

Looking back at 21 days:

**Phase 1 (Days 1-5)**: The foundations
- Classical computing hits exponential walls
- Qubits are 2-level quantum systems with complex amplitudes
- Superposition: genuinely in multiple states simultaneously
- Bloch sphere: geometric picture of single-qubit states
- Measurement: probabilistic, irreversible, basis-dependent

**Phase 2 (Days 6-12)**: Quantum mechanics for computing
- Multi-qubit systems: exponential state space
- Entanglement: non-classical correlations, Bell states
- Quantum gates: unitary transformations, universal gate sets
- Circuits: the standard model of quantum computation
- Interference: the engine of quantum speedups
- Linear algebra: the mathematical language
- Qiskit: the practical tool

**Phase 3 (Days 13-17)**: Quantum algorithms
- Deutsch-Jozsa: first provable exponential speedup
- Grover's: quadratic speedup for search
- QFT: exponentially efficient Fourier transform
- Shor's: exponential speedup for factoring
- Quantum advantage: honest assessment of where we are

**Phase 4 (Days 18-21)**: The real world
- Hardware: superconducting, trapped ion, neutral atom
- Noise: decoherence, T1/T2, gate errors
- Error correction: the path to fault tolerance
- This project: integration

---

## 3. Where to Go From Here

**Deepen your understanding**:
- Nielsen & Chuang "Quantum Computation and Quantum Information" — the definitive textbook
- Preskill's lecture notes (free online) — rigorous and comprehensive
- Qiskit Textbook (qiskit.org/learn) — hands-on with real hardware

**Get hands-on**:
- IBM Quantum (quantum.ibm.com) — free access to real quantum hardware
- Run your circuits on actual quantum computers
- Explore the Qiskit ecosystem (Qiskit Nature, Qiskit Finance, etc.)

**Follow the field**:
- arXiv quant-ph — preprints of latest research
- Quantum Computing Report — industry news
- IBM, Google, IonQ, Quantinuum blogs — hardware updates

**Contribute**:
- Qiskit is open source — contribute algorithms, tutorials, bug fixes
- Quantum open source foundation (qosf.org) — community projects

---

## Code: Complete Final Project

```python
# day-21/final_project.py
# Complete quantum search application integrating all concepts

import numpy as np
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, depolarizing_error, thermal_relaxation_error
from qiskit.quantum_info import Statevector
import matplotlib.pyplot as plt
import time

simulator = AerSimulator()

# ─── Database ────────────────────────────────────────────────────────────────

DATABASE = {
    0: "Alice",
    1: "Bob",
    2: "Charlie",
    3: "Diana",
    4: "Eve",
    5: "Frank",
    6: "Grace",
    7: "Heidi",
}

# ─── Grover Components ───────────────────────────────────────────────────────

def grover_oracle(n, target):
    qc = QuantumCircuit(n)
    bits = format(target, f'0{n}b')
    for i, b in enumerate(reversed(bits)):
        if b == '0': qc.x(i)
    if n == 1: qc.z(0)
    elif n == 2: qc.cz(0, 1)
    else:
        qc.h(n-1)
        qc.mcx(list(range(n-1)), n-1)
        qc.h(n-1)
    for i, b in enumerate(reversed(bits)):
        if b == '0': qc.x(i)
    return qc

def grover_diffusion(n):
    qc = QuantumCircuit(n)
    for i in range(n): qc.h(i)
    for i in range(n): qc.x(i)
    if n == 1: qc.z(0)
    elif n == 2: qc.cz(0, 1)
    else:
        qc.h(n-1)
        qc.mcx(list(range(n-1)), n-1)
        qc.h(n-1)
    for i in range(n): qc.x(i)
    for i in range(n): qc.h(i)
    return qc

def build_grover(n, target, iterations):
    qc = QuantumCircuit(n, n)
    for i in range(n): qc.h(i)
    oracle = grover_oracle(n, target)
    diffusion = grover_diffusion(n)
    for _ in range(iterations):
        qc.compose(oracle, inplace=True)
        qc.compose(diffusion, inplace=True)
    qc.measure_all()
    return qc

# ─── Classical Search ─────────────────────────────────────────────────────────

def classical_search(database, target_name):
    for idx, name in database.items():
        if name == target_name:
            return idx
    return -1

# ─── Main Demo ────────────────────────────────────────────────────────────────

def quantum_search_demo(target_name):
    print(f"\n{'='*60}")
    print(f"QUANTUM SEARCH: Looking for '{target_name}'")
    print(f"{'='*60}\n")
    
    n = 3  # 3 qubits for 8 entries
    N = 2**n
    target_idx = {v: k for k, v in DATABASE.items()}[target_name]
    optimal_iters = max(1, round(np.pi / 4 * np.sqrt(N)))
    
    print(f"Database: {DATABASE}")
    print(f"Target: '{target_name}' at index {target_idx}")
    print(f"N={N}, optimal Grover iterations={optimal_iters}\n")
    
    # Classical search
    t0 = time.perf_counter()
    classical_result = classical_search(DATABASE, target_name)
    classical_time = time.perf_counter() - t0
    print(f"Classical search: found at index {classical_result} (checked {classical_result+1} items)")
    
    # Quantum search (ideal)
    qc = build_grover(n, target_idx, optimal_iters)
    t0 = time.perf_counter()
    counts = simulator.run(qc, shots=1000).result().get_counts()
    quantum_time = time.perf_counter() - t0
    
    target_str = format(target_idx, f'0{n}b')
    success_rate = counts.get(target_str, 0) / 1000
    top_result = max(counts, key=counts.get)
    found_name = DATABASE.get(int(top_result, 2), "Unknown")
    
    print(f"\nQuantum search (ideal):")
    print(f"  Grover iterations: {optimal_iters}")
    print(f"  Success rate: {success_rate*100:.1f}%")
    print(f"  Top result: |{top_result}⟩ = index {int(top_result,2)} = '{found_name}'")
    print(f"  Correct: {'✓' if found_name == target_name else '✗'}")
    
    # Quantum search (noisy)
    nm = NoiseModel()
    nm.add_all_qubit_quantum_error(depolarizing_error(0.005, 1), ['h', 'x'])
    nm.add_all_qubit_quantum_error(depolarizing_error(0.01, 2), ['cx'])
    noisy_sim = AerSimulator(noise_model=nm)
    noisy_counts = noisy_sim.run(qc, shots=1000).result().get_counts()
    noisy_success = noisy_counts.get(target_str, 0) / 1000
    
    print(f"\nQuantum search (noisy, 0.5% gate error):")
    print(f"  Success rate: {noisy_success*100:.1f}%")
    print(f"  Degradation: {(success_rate - noisy_success)*100:.1f}%")
    
    return counts, noisy_counts, target_str

def amplitude_evolution_plot(target_idx, n=3):
    """Plot how target amplitude grows over iterations."""
    N = 2**n
    optimal = int(np.pi / 4 * np.sqrt(N))
    probs = []
    
    for iters in range(optimal + 3):
        qc = QuantumCircuit(n)
        for i in range(n): qc.h(i)
        for _ in range(iters):
            qc.compose(grover_oracle(n, target_idx), inplace=True)
            qc.compose(grover_diffusion(n), inplace=True)
        sv = Statevector.from_instruction(qc)
        probs.append(abs(sv.data[target_idx])**2)
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
    fig.suptitle("Grover's Algorithm — Final Project Analysis", fontsize=14)
    
    # Left: amplitude evolution
    ax1.plot(probs, 'o-', color='#7c3aed', linewidth=2, markersize=8)
    ax1.axvline(x=optimal, color='#db2777', linestyle='--', label=f'Optimal ({optimal})')
    ax1.axhline(y=1/N, color='gray', linestyle=':', label=f'Initial 1/N={1/N:.3f}')
    ax1.set_xlabel('Grover Iterations')
    ax1.set_ylabel('P(target)')
    ax1.set_title('Amplitude Amplification')
    ax1.legend(); ax1.grid(alpha=0.3)
    ax1.set_ylim(0, 1.05)
    
    # Right: final distribution
    qc_final = build_grover(n, target_idx, optimal)
    counts = simulator.run(qc_final, shots=1000).result().get_counts()
    
    states = [format(i, f'0{n}b') for i in range(N)]
    heights = [counts.get(s, 0)/1000 for s in states]
    colors = ['#fbbf24' if i == target_idx else '#4f46e5' for i in range(N)]
    
    ax2.bar(range(N), heights, color=colors, edgecolor='white')
    ax2.set_xticks(range(N))
    ax2.set_xticklabels([f"|{s}⟩\n{DATABASE[i]}" for i, s in enumerate(states)], fontsize=7)
    ax2.set_ylabel('Probability')
    ax2.set_title(f'Final Measurement Distribution\n(target={DATABASE[target_idx]} highlighted)')
    ax2.grid(axis='y', alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('day-21/final_project_analysis.png', dpi=100, bbox_inches='tight')
    plt.show()
    print("\nAnalysis plot saved: day-21/final_project_analysis.png")

def print_summary():
    print("\n" + "="*60)
    print("21 DAYS OF QUANTUM COMPUTING — COMPLETE")
    print("="*60)
    print("""
What you now understand:

FOUNDATIONS
  ✓ Classical bits vs quantum qubits
  ✓ Superposition: genuinely in multiple states
  ✓ Bloch sphere: geometric qubit visualization
  ✓ Measurement: probabilistic, irreversible

QUANTUM MECHANICS
  ✓ Multi-qubit systems: exponential state space
  ✓ Entanglement: non-classical correlations
  ✓ Quantum gates: unitary transformations
  ✓ Interference: the engine of quantum speedups
  ✓ Linear algebra: the mathematical language

ALGORITHMS
  ✓ Deutsch-Jozsa: first exponential speedup
  ✓ Grover's: quadratic search speedup
  ✓ QFT: exponential Fourier transform
  ✓ Shor's: exponential factoring speedup

REAL WORLD
  ✓ Hardware: superconducting, trapped ion, neutral atom
  ✓ Noise: decoherence, T1/T2, gate errors
  ✓ Error correction: the path to fault tolerance
  ✓ Quantum advantage: honest assessment

You're ready to:
  → Read quantum computing papers
  → Run experiments on IBM Quantum hardware
  → Implement quantum algorithms in Qiskit
  → Follow and contribute to the field
""")

if __name__ == "__main__":
    # Run the complete demo
    counts, noisy_counts, target_str = quantum_search_demo("Grace")
    amplitude_evolution_plot(6)  # Grace is at index 6
    print_summary()
```

**To run:**
```bash
python day-21/final_project.py
```

---

## Reflection: What Makes Quantum Computing Hard

After 21 days, you understand why quantum computing is both powerful and difficult:

**Powerful because**:
- Superposition allows exploring exponentially many states simultaneously
- Interference allows extracting global properties in few queries
- Entanglement creates correlations with no classical equivalent

**Difficult because**:
- Decoherence destroys quantum states in microseconds
- Every gate introduces errors
- Error correction requires enormous overhead
- The problems with quantum advantage are specific and narrow

**The honest picture**:
Quantum computing is real, the algorithms are proven, and the hardware is advancing rapidly. But we're still years away from practical quantum advantage on real-world problems. The field is worth following closely — and you now have the foundation to do so intelligently.

---

## Summary

You've completed 21 days of quantum computing. You understand the physics, the mathematics, the algorithms, the hardware, and the limitations. You can read papers, write code, and think clearly about what quantum computers can and cannot do. The journey from here is yours to define.
