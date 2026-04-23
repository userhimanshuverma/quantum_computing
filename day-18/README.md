# Day 18 — Quantum Hardware

## What We're Covering Today

Quantum algorithms run on physical hardware. Today we understand the main hardware platforms, their trade-offs, and what the current state of the art actually looks like.

---

## 1. What Makes a Good Qubit?

A physical qubit must satisfy several competing requirements:

**Isolation**: Must be isolated from the environment to maintain quantum coherence (superposition and entanglement)

**Control**: Must be precisely controllable to apply gates

**Readout**: Must be measurable to extract results

**Scalability**: Must be manufacturable in large numbers

**Connectivity**: Must be able to interact with other qubits for 2-qubit gates

These requirements often conflict. Better isolation means harder to control. Easier to manufacture means more noise.

---

## 2. Superconducting Qubits

**Used by**: IBM, Google, Rigetti

**How it works**: A tiny superconducting circuit (Josephson junction) cooled to ~15 millikelvin. Two energy levels of the circuit act as |0⟩ and |1⟩. Controlled with microwave pulses.

**Pros**:
- Manufacturable with existing chip fabrication technology
- Fast gate times (~10-100 nanoseconds)
- Relatively easy to scale up

**Cons**:
- Requires extreme cooling (colder than outer space)
- Short coherence times (~100 microseconds)
- Limited qubit connectivity (nearest-neighbor)
- High error rates (~0.1-1% per gate)

**Current state**: IBM has 1000+ qubit processors. Google's Sycamore has 53 qubits with ~0.1% 2-qubit gate error.

---

## 3. Trapped Ion Qubits

**Used by**: IonQ, Quantinuum (formerly Honeywell)

**How it works**: Individual ions (charged atoms) suspended in electromagnetic traps. Two energy levels of the ion act as |0⟩ and |1⟩. Controlled with laser pulses.

**Pros**:
- Very long coherence times (~minutes to hours)
- High gate fidelity (~99.9% for 2-qubit gates)
- All-to-all connectivity (any qubit can interact with any other)
- Identical qubits (all ions of the same element are identical)

**Cons**:
- Slow gate times (~milliseconds — 1000x slower than superconducting)
- Hard to scale beyond ~100 qubits
- Complex laser systems required

**Current state**: IonQ has 32 qubits with very high fidelity. Quantinuum's H2 has 56 qubits.

---

## 4. Photonic Qubits

**Used by**: PsiQuantum, Xanadu

**How it works**: Individual photons (particles of light). Polarization or path encodes |0⟩ and |1⟩.

**Pros**:
- Room temperature operation
- Natural for quantum communication
- Photons travel at light speed — ideal for networking

**Cons**:
- Photons are hard to store (they travel away)
- Photon-photon interactions are weak (hard to make 2-qubit gates)
- High photon loss rates

**Current state**: Xanadu's Borealis demonstrated quantum advantage on a specific sampling task. PsiQuantum is building toward fault-tolerant photonic quantum computing.

---

## 5. Neutral Atom Qubits

**Used by**: QuEra, Pasqal, Atom Computing

**How it works**: Individual neutral atoms trapped in optical tweezers (focused laser beams). Rydberg states enable qubit interactions.

**Pros**:
- Scalable to thousands of qubits
- Reconfigurable connectivity
- Long coherence times

**Cons**:
- Slower gates than superconducting
- Still maturing technology

**Current state**: QuEra's Aquila has 256 qubits. Atom Computing demonstrated 1180 qubits.

---

## 6. Key Metrics

| Metric | What It Measures | Good Value |
|---|---|---|
| T1 (relaxation time) | How long qubit stays in |1⟩ | > 100 μs |
| T2 (coherence time) | How long superposition lasts | > 100 μs |
| Gate fidelity | Accuracy of gate operations | > 99.9% |
| Readout fidelity | Accuracy of measurement | > 99% |
| Qubit count | Number of qubits | More is better |
| Connectivity | Which qubits can interact | More is better |

---

## Key Takeaways

- Multiple hardware platforms exist, each with different trade-offs
- Superconducting: fast, scalable, but noisy and needs extreme cooling
- Trapped ion: slow but very accurate, limited scale
- Photonic: room temperature, natural for communication, hard to scale
- Neutral atom: promising scalability, still maturing
- No platform has yet achieved fault-tolerant quantum computing
- The "best" platform depends on the application

---

## Code: Hardware Comparison and Simulation

```python
# day-18/hardware.py
# Simulating hardware characteristics and comparing platforms

import numpy as np
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit_aer.noise import (NoiseModel, depolarizing_error,
                               thermal_relaxation_error, ReadoutError)
import matplotlib.pyplot as plt

def build_hardware_noise_model(platform='superconducting'):
    """
    Build a noise model approximating different hardware platforms.
    """
    nm = NoiseModel()
    
    if platform == 'superconducting':
        # IBM-like parameters
        t1 = 100e-6    # 100 microseconds
        t2 = 80e-6     # 80 microseconds
        gate_time_1q = 50e-9   # 50 nanoseconds
        gate_time_2q = 300e-9  # 300 nanoseconds
        readout_error = 0.02   # 2%
        
    elif platform == 'trapped_ion':
        # IonQ-like parameters
        t1 = 1.0       # 1 second
        t2 = 0.5       # 0.5 seconds
        gate_time_1q = 10e-6   # 10 microseconds
        gate_time_2q = 200e-6  # 200 microseconds
        readout_error = 0.005  # 0.5%
    
    # 1-qubit thermal relaxation
    error_1q = thermal_relaxation_error(t1, t2, gate_time_1q)
    nm.add_all_qubit_quantum_error(error_1q, ['h', 'x', 'z', 's', 't'])
    
    # 2-qubit thermal relaxation
    error_2q = thermal_relaxation_error(t1, t2, gate_time_2q).expand(
                thermal_relaxation_error(t1, t2, gate_time_2q))
    nm.add_all_qubit_quantum_error(error_2q, ['cx'])
    
    # Readout error
    ro_error = ReadoutError([[1-readout_error, readout_error],
                              [readout_error, 1-readout_error]])
    nm.add_all_qubit_readout_error(ro_error)
    
    return nm

def compare_platforms():
    """Compare Bell state fidelity across simulated hardware platforms."""
    print("=== Hardware Platform Comparison ===\n")
    
    # Bell state circuit
    qc = QuantumCircuit(2, 2)
    qc.h(0)
    qc.cx(0, 1)
    qc.measure_all()
    
    ideal_sim = AerSimulator()
    ideal_counts = ideal_sim.run(qc, shots=1000).result().get_counts()
    
    print("Ideal Bell state:")
    for state, count in sorted(ideal_counts.items()):
        print(f"  |{state}⟩: {count} ({count/10:.1f}%)")
    
    for platform in ['superconducting', 'trapped_ion']:
        nm = build_hardware_noise_model(platform)
        noisy_sim = AerSimulator(noise_model=nm)
        noisy_counts = noisy_sim.run(qc, shots=1000).result().get_counts()
        
        # Fidelity: fraction of correct outcomes
        correct = noisy_counts.get('00', 0) + noisy_counts.get('11', 0)
        fidelity = correct / 1000
        
        print(f"\n{platform.replace('_', ' ').title()} simulation:")
        for state, count in sorted(noisy_counts.items()):
            print(f"  |{state}⟩: {count} ({count/10:.1f}%)")
        print(f"  Bell state fidelity: {fidelity:.3f}")

def coherence_time_demo():
    """Show how coherence time limits circuit depth."""
    print("\n=== Coherence Time vs Circuit Depth ===\n")
    
    # Simulate a qubit decaying over time
    t1 = 100e-6   # 100 microseconds T1
    gate_time = 50e-9  # 50 ns per gate
    
    print(f"T1 = {t1*1e6:.0f} μs, gate time = {gate_time*1e9:.0f} ns")
    print(f"Max gates before significant decay: {int(t1/gate_time)}")
    print()
    
    depths = [1, 10, 100, 500, 1000, 2000]
    print(f"{'Depth':>8} {'Time (μs)':>12} {'Survival prob':>16}")
    print("-" * 40)
    
    for depth in depths:
        time = depth * gate_time
        survival = np.exp(-time / t1)
        print(f"{depth:>8} {time*1e6:>12.3f} {survival:>16.4f}")

def hardware_summary_table():
    """Print a comparison table of hardware platforms."""
    print("\n=== Hardware Platform Summary ===\n")
    
    platforms = {
        'Superconducting': {
            'Companies': 'IBM, Google, Rigetti',
            'T1': '~100 μs',
            'Gate time (1q)': '~50 ns',
            'Gate time (2q)': '~300 ns',
            '2q fidelity': '~99.5%',
            'Qubits (2024)': '1000+',
            'Connectivity': 'Nearest-neighbor',
            'Temperature': '~15 mK',
        },
        'Trapped Ion': {
            'Companies': 'IonQ, Quantinuum',
            'T1': '~minutes',
            'Gate time (1q)': '~10 μs',
            'Gate time (2q)': '~200 μs',
            '2q fidelity': '~99.9%',
            'Qubits (2024)': '~50-100',
            'Connectivity': 'All-to-all',
            'Temperature': 'Room temp (trap)',
        },
        'Neutral Atom': {
            'Companies': 'QuEra, Pasqal',
            'T1': '~seconds',
            'Gate time (1q)': '~1 μs',
            'Gate time (2q)': '~1 ms',
            '2q fidelity': '~99%',
            'Qubits (2024)': '~1000',
            'Connectivity': 'Reconfigurable',
            'Temperature': 'Room temp (trap)',
        },
    }
    
    for platform, specs in platforms.items():
        print(f"--- {platform} ---")
        for key, val in specs.items():
            print(f"  {key:<20}: {val}")
        print()

if __name__ == "__main__":
    compare_platforms()
    coherence_time_demo()
    hardware_summary_table()
```

**To run:**
```bash
python day-18/hardware.py
```

---

## Summary

Quantum hardware is diverse and rapidly evolving. Superconducting qubits lead in scale; trapped ions lead in fidelity. Each platform has fundamental trade-offs between coherence, speed, and scalability. No platform has yet achieved the fault-tolerant operation needed for the most powerful quantum algorithms. Understanding hardware constraints is essential for designing practical quantum algorithms — which is why tomorrow we focus on noise and decoherence.
