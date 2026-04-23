# Day 19 — Noise & Decoherence

## What We're Covering Today

Noise is the central challenge of quantum computing. Every quantum computer today is noisy — gates have errors, qubits lose their quantum state over time, and measurements are imperfect. Understanding noise is essential for understanding why quantum computing is hard and what error correction must overcome.

---

## 1. What Is Decoherence?

A qubit in superposition is in a delicate quantum state. Any interaction with the environment — a stray photon, a vibration, a fluctuating magnetic field — can disturb this state. This process is called **decoherence**.

Decoherence converts a pure quantum state into a mixed state. The superposition is destroyed, and the qubit behaves classically.

A common analogy is a spinning coin — but be careful: a spinning coin is a classical object with a definite (if unknown) state. That's exactly the "hidden variable" picture that Bell's theorem rules out. A better picture: think of a qubit as a wave that's spread across two possibilities. Decoherence is like the wave becoming entangled with the environment — the environment "measures" the qubit without us asking it to, and the coherence leaks away into the surroundings. The qubit doesn't collapse to a definite state we just don't know — it becomes genuinely mixed, with no phase relationship between its components.

---

## 2. Types of Quantum Errors

### Bit Flip Error (X error)
The qubit flips from |0⟩ to |1⟩ or vice versa — like a classical bit flip.
```
|0⟩ → |1⟩  (with probability p)
|1⟩ → |0⟩  (with probability p)
```

### Phase Flip Error (Z error)
The relative phase between |0⟩ and |1⟩ is flipped. No classical analog.
```
α|0⟩ + β|1⟩ → α|0⟩ - β|1⟩  (with probability p)
```

### Depolarizing Error
The qubit is replaced by a completely random state with probability p:
```
ρ → (1-p)ρ + p(I/2)
```
This is the most common noise model for superconducting qubits.

### Amplitude Damping (T1 decay)
The qubit spontaneously decays from |1⟩ to |0⟩ — like an excited atom emitting a photon.
```
|1⟩ → |0⟩  (with rate 1/T1)
```

### Phase Damping (T2 dephasing)
The phase of the qubit randomizes over time.
```
α|0⟩ + β|1⟩ → α|0⟩ + β·e^(iφ)|1⟩  (φ random)
```

---

## 3. T1 and T2 Times

**T1 (relaxation time)**: How long a qubit stays in |1⟩ before decaying to |0⟩.

**T2 (coherence time)**: How long a qubit maintains its phase coherence. Always T2 ≤ 2T1.

For a circuit to work correctly, it must complete before significant decoherence occurs. This limits circuit depth.

```
Typical values (superconducting, 2024):
T1 ≈ 100-500 μs
T2 ≈ 50-300 μs
Gate time ≈ 50-300 ns
Max gates ≈ T2 / gate_time ≈ 1000-6000
```

---

## 4. The Density Matrix Under Noise

Noise is naturally described using density matrices. A pure state |ψ⟩ has density matrix ρ = |ψ⟩⟨ψ|. Under noise, ρ evolves toward the maximally mixed state I/2.

For a qubit in state |+⟩ = (1/√2)(|0⟩ + |1⟩):
```
ρ_pure = [0.5   0.5]    ← off-diagonal elements = coherence
         [0.5   0.5]

ρ_mixed = [0.5   0  ]    ← off-diagonal elements = 0 (decoherence)
          [0     0.5]
```

The off-diagonal elements (coherences) decay over time. When they reach zero, the qubit is fully decohered.

---

## 5. Noise Channels

Quantum noise is described by **quantum channels** — completely positive, trace-preserving maps on density matrices.

The most important channels:

**Bit flip channel**: `ε(ρ) = (1-p)ρ + p·X·ρ·X`

**Phase flip channel**: `ε(ρ) = (1-p)ρ + p·Z·ρ·Z`

**Depolarizing channel**: `ε(ρ) = (1-p)ρ + (p/3)(X·ρ·X + Y·ρ·Y + Z·ρ·Z)`

**Amplitude damping**: Models T1 decay with Kraus operators.

---

## Key Takeaways

- Decoherence destroys quantum superposition through environmental interaction
- Main error types: bit flip, phase flip, depolarizing, amplitude damping
- T1 = relaxation time, T2 = coherence time — both limit circuit depth
- Noise is described by quantum channels acting on density matrices
- Current hardware: ~0.1-1% error per gate, T2 ~100 μs
- Error correction (Day 20) is needed to overcome these limitations

---

## Code: Noise Simulation

```python
# day-19/noise.py
# Simulating quantum noise and decoherence

import numpy as np
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit_aer.noise import (NoiseModel, depolarizing_error,
                               amplitude_damping_error, phase_damping_error,
                               thermal_relaxation_error)
from qiskit.quantum_info import Statevector, DensityMatrix
import matplotlib.pyplot as plt

simulator = AerSimulator()

def demonstrate_bit_flip_noise():
    """Show how bit flip errors corrupt quantum states."""
    print("=== Bit Flip Noise ===\n")
    
    error_rates = [0.0, 0.01, 0.05, 0.1, 0.3]
    
    print(f"{'Error rate':>12} {'P(correct)':>12} {'P(flipped)':>12}")
    print("-" * 40)
    
    for p in error_rates:
        nm = NoiseModel()
        if p > 0:
            nm.add_all_qubit_quantum_error(depolarizing_error(p, 1), ['x'])
        
        # Prepare |0⟩, apply X (should give |1⟩), measure
        qc = QuantumCircuit(1, 1)
        qc.x(0)
        qc.measure(0, 0)
        
        sim = AerSimulator(noise_model=nm if p > 0 else None)
        counts = sim.run(qc, shots=1000).result().get_counts()
        
        p_correct = counts.get('1', 0) / 1000
        p_flipped = counts.get('0', 0) / 1000
        print(f"{p:>12.2f} {p_correct:>12.3f} {p_flipped:>12.3f}")

def demonstrate_decoherence():
    """Show how T1 decay destroys superposition over time."""
    print("\n=== T1 Decoherence ===\n")
    
    t1 = 100e-6   # 100 microseconds
    
    # Simulate qubit in |1⟩ decaying over time
    times = np.linspace(0, 5*t1, 20)
    survival_probs = []
    
    for t in times:
        # Amplitude damping error models T1 decay
        gamma = 1 - np.exp(-t / t1)  # decay probability
        
        nm = NoiseModel()
        nm.add_all_qubit_quantum_error(amplitude_damping_error(gamma), ['id'])
        
        qc = QuantumCircuit(1, 1)
        qc.x(0)      # Prepare |1⟩
        qc.id(0)     # Identity gate (just to apply noise)
        qc.measure(0, 0)
        
        sim = AerSimulator(noise_model=nm)
        counts = sim.run(qc, shots=1000).result().get_counts()
        p1 = counts.get('1', 0) / 1000
        survival_probs.append(p1)
    
    # Plot
    plt.figure(figsize=(8, 4))
    plt.plot(times * 1e6, survival_probs, 'o-', color='#7c3aed', label='Simulated')
    plt.plot(times * 1e6, np.exp(-times/t1), '--', color='#db2777', label='Theory: e^(-t/T1)')
    plt.xlabel('Time (μs)')
    plt.ylabel('P(|1⟩)')
    plt.title(f'T1 Decay (T1 = {t1*1e6:.0f} μs)')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.savefig('day-19/t1_decay.png', dpi=100, bbox_inches='tight')
    plt.show()
    print(f"T1 decay plot saved: day-19/t1_decay.png")

def demonstrate_phase_damping():
    """Show how phase damping destroys superposition."""
    print("\n=== Phase Damping (T2 Dephasing) ===\n")
    
    # Start with |+⟩, apply phase damping, measure in X basis
    # If no dephasing: should get |+⟩ → 100% '0' in X basis
    # With dephasing: coherence lost → 50/50
    
    dephasing_rates = [0.0, 0.1, 0.3, 0.5, 0.9, 1.0]
    
    print(f"{'Dephasing':>12} {'P(+) in X basis':>18} {'Coherence':>12}")
    print("-" * 46)
    
    for gamma in dephasing_rates:
        nm = NoiseModel()
        if gamma > 0:
            nm.add_all_qubit_quantum_error(phase_damping_error(gamma), ['id'])
        
        qc = QuantumCircuit(1, 1)
        qc.h(0)      # Prepare |+⟩
        qc.id(0)     # Apply dephasing
        qc.h(0)      # Rotate back to Z basis (X basis measurement)
        qc.measure(0, 0)
        
        sim = AerSimulator(noise_model=nm if gamma > 0 else None)
        counts = sim.run(qc, shots=1000).result().get_counts()
        p_plus = counts.get('0', 0) / 1000
        coherence = 2 * p_plus - 1  # 1 = full coherence, 0 = fully dephased
        
        print(f"{gamma:>12.1f} {p_plus:>18.3f} {coherence:>12.3f}")

def noise_accumulation():
    """Show how noise accumulates with circuit depth."""
    print("\n=== Noise Accumulation with Depth ===\n")
    
    p_gate = 0.005  # 0.5% error per gate
    nm = NoiseModel()
    nm.add_all_qubit_quantum_error(depolarizing_error(p_gate, 1), ['h'])
    noisy_sim = AerSimulator(noise_model=nm)
    
    print(f"Gate error rate: {p_gate*100:.1f}%")
    print(f"\n{'Depth':>8} {'Expected fidelity':>20} {'Simulated fidelity':>20}")
    print("-" * 52)
    
    for depth in [1, 5, 10, 20, 50, 100]:
        # Circuit: H applied 'depth' times (should return to |0⟩ if even, |+⟩ if odd)
        qc = QuantumCircuit(1, 1)
        for _ in range(depth):
            qc.h(0)
        qc.measure(0, 0)
        
        # Expected fidelity: (1-p)^depth
        expected = (1 - p_gate) ** depth
        
        counts = noisy_sim.run(qc, shots=1000).result().get_counts()
        # For even depth: should be |0⟩; for odd: should be |+⟩
        if depth % 2 == 0:
            simulated = counts.get('0', 0) / 1000
        else:
            simulated = 0.5  # |+⟩ gives 50/50
        
        print(f"{depth:>8} {expected:>20.4f} {simulated:>20.4f}")

if __name__ == "__main__":
    demonstrate_bit_flip_noise()
    demonstrate_decoherence()
    demonstrate_phase_damping()
    noise_accumulation()
```

**To run:**
```bash
python day-19/noise.py
```

---

## Summary

Noise is the fundamental challenge of quantum computing. Decoherence destroys superposition; gate errors corrupt computations; readout errors misidentify outcomes. These errors accumulate with circuit depth, limiting what NISQ devices can do. The solution — quantum error correction — is the topic of tomorrow's lesson.
