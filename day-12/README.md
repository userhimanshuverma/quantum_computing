# Day 12 — Qiskit Introduction

## What We're Covering Today

Qiskit is IBM's open-source quantum computing framework. It's the most widely used tool for quantum programming and gives you access to both simulators and real quantum hardware. Today we learn Qiskit properly — its structure, key components, and how to use it effectively.

---

## 1. Qiskit's Architecture

Qiskit has several components:

- **qiskit**: Core circuit building and transpilation
- **qiskit-aer**: High-performance simulators (what we use for local simulation)
- **qiskit-ibm-runtime**: Access to IBM's real quantum hardware
- **qiskit.quantum_info**: Tools for analyzing quantum states and operators

For this course, we primarily use `qiskit` and `qiskit-aer`.

---

## 2. The Qiskit Workflow

```
1. Build circuit (QuantumCircuit)
        ↓
2. Transpile (optimize for target backend)
        ↓
3. Run (on simulator or real hardware)
        ↓
4. Analyze results (counts, statevectors)
```

---

## 3. QuantumCircuit — The Core Object

```python
from qiskit import QuantumCircuit

# Create circuit with 2 qubits and 2 classical bits
qc = QuantumCircuit(2, 2)

# Apply gates
qc.h(0)        # Hadamard on qubit 0
qc.cx(0, 1)    # CNOT: qubit 0 controls qubit 1
qc.measure([0, 1], [0, 1])  # Measure both qubits

# Draw the circuit
print(qc.draw(output='text'))
```

---

## 4. Simulators

Qiskit Aer provides several simulators:

**AerSimulator** (default): Simulates measurement outcomes. Returns counts.
```python
from qiskit_aer import AerSimulator
sim = AerSimulator()
job = sim.run(qc, shots=1000)
counts = job.result().get_counts()
```

**Statevector simulation**: Get the exact quantum state (no measurement noise).
```python
from qiskit.quantum_info import Statevector
sv = Statevector.from_instruction(qc_without_measurement)
print(sv)
```

**Density matrix simulation**: For mixed states and noise modeling.
```python
from qiskit.quantum_info import DensityMatrix
dm = DensityMatrix.from_instruction(qc)
```

---

## 5. Transpilation

Real quantum hardware has limited connectivity — not every qubit can directly interact with every other. **Transpilation** rewrites your circuit to match the hardware's constraints.

```python
from qiskit import transpile
from qiskit_aer import AerSimulator

backend = AerSimulator()
transpiled = transpile(qc, backend)
print(f"Original depth: {qc.depth()}")
print(f"Transpiled depth: {transpiled.depth()}")
```

---

## 6. Accessing Real Hardware

With an IBM Quantum account, you can run on real quantum computers:

```python
from qiskit_ibm_runtime import QiskitRuntimeService

# Save your API token (one time)
QiskitRuntimeService.save_account(channel="ibm_quantum", token="YOUR_TOKEN")

# Load and get a backend
service = QiskitRuntimeService()
backend = service.least_busy(operational=True, simulator=False)
print(f"Running on: {backend.name}")
```

For this course, we'll use simulators — they're faster and free.

---

## Key Takeaways

- Qiskit is the standard quantum programming framework
- QuantumCircuit is the core object — build circuits by adding gates
- AerSimulator runs circuits locally and returns measurement counts
- Statevector gives the exact quantum state (useful for debugging)
- Transpilation adapts circuits to hardware constraints
- Real hardware access requires an IBM Quantum account (free tier available)

---

## Code: Qiskit Deep Dive

```python
# day-12/qiskit_intro.py
# Comprehensive Qiskit introduction

from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import AerSimulator
from qiskit.quantum_info import Statevector, Operator, DensityMatrix
from qiskit.visualization import plot_histogram, plot_state_city
import matplotlib.pyplot as plt
import numpy as np

simulator = AerSimulator()

def basic_circuit_demo():
    """Build and run a basic circuit."""
    print("=== Basic Circuit Demo ===\n")
    
    # Named registers make circuits more readable
    qr = QuantumRegister(2, 'q')
    cr = ClassicalRegister(2, 'c')
    qc = QuantumCircuit(qr, cr)
    
    qc.h(qr[0])
    qc.cx(qr[0], qr[1])
    qc.measure(qr, cr)
    
    print(qc.draw(output='text'))
    print(f"\nCircuit properties:")
    print(f"  Qubits: {qc.num_qubits}")
    print(f"  Classical bits: {qc.num_clbits}")
    print(f"  Depth: {qc.depth()}")
    print(f"  Gate counts: {qc.count_ops()}")
    
    counts = simulator.run(qc, shots=1000).result().get_counts()
    print(f"\nResults: {dict(sorted(counts.items()))}")

def statevector_analysis():
    """Analyze quantum states using Statevector."""
    print("\n=== Statevector Analysis ===\n")
    
    # Build circuit without measurement
    qc = QuantumCircuit(2)
    qc.h(0)
    qc.cx(0, 1)
    
    sv = Statevector.from_instruction(qc)
    
    print(f"State vector: {sv.data.round(4)}")
    print(f"\nProbabilities:")
    probs = sv.probabilities_dict()
    for state, prob in sorted(probs.items()):
        print(f"  |{state}⟩: {prob:.4f} ({prob*100:.2f}%)")
    
    print(f"\nIs pure state: {sv.is_valid()}")
    print(f"Purity: {DensityMatrix(sv).purity():.4f}")

def transpilation_demo():
    """Show how transpilation optimizes circuits."""
    print("\n=== Transpilation Demo ===\n")
    
    # A circuit with redundant gates
    qc = QuantumCircuit(2)
    qc.h(0)
    qc.h(0)   # H twice = identity (redundant)
    qc.x(1)
    qc.x(1)   # X twice = identity (redundant)
    qc.cx(0, 1)
    
    print(f"Original circuit:")
    print(qc.draw(output='text'))
    print(f"Original depth: {qc.depth()}, gates: {qc.count_ops()}")
    
    # Transpile with optimization
    transpiled = transpile(qc, simulator, optimization_level=3)
    print(f"\nTranspiled circuit:")
    print(transpiled.draw(output='text'))
    print(f"Transpiled depth: {transpiled.depth()}, gates: {transpiled.count_ops()}")

def noise_free_vs_noisy():
    """Compare ideal simulation with a simple noise model."""
    print("\n=== Ideal vs Noisy Simulation ===\n")
    
    from qiskit_aer.noise import NoiseModel, depolarizing_error
    
    # Build Bell state circuit
    qc = QuantumCircuit(2, 2)
    qc.h(0)
    qc.cx(0, 1)
    qc.measure_all()
    
    # Ideal simulation
    ideal_counts = simulator.run(qc, shots=1000).result().get_counts()
    
    # Noisy simulation (1% depolarizing error on each gate)
    noise_model = NoiseModel()
    error = depolarizing_error(0.01, 1)   # 1% error on 1-qubit gates
    error_2q = depolarizing_error(0.02, 2) # 2% error on 2-qubit gates
    noise_model.add_all_qubit_quantum_error(error, ['h', 'x'])
    noise_model.add_all_qubit_quantum_error(error_2q, ['cx'])
    
    noisy_sim = AerSimulator(noise_model=noise_model)
    noisy_counts = noisy_sim.run(qc, shots=1000).result().get_counts()
    
    print("Ideal Bell state (should be only |00⟩ and |11⟩):")
    for state, count in sorted(ideal_counts.items()):
        print(f"  |{state}⟩: {count} ({count/10:.1f}%)")
    
    print("\nNoisy Bell state (1% gate error — notice |01⟩ and |10⟩ appear):")
    for state, count in sorted(noisy_counts.items()):
        print(f"  |{state}⟩: {count} ({count/10:.1f}%)")

def parameter_circuits():
    """Parameterized circuits — useful for variational algorithms."""
    print("\n=== Parameterized Circuits ===\n")
    
    from qiskit.circuit import Parameter
    
    theta = Parameter('θ')
    
    qc = QuantumCircuit(1, 1)
    qc.ry(theta, 0)   # Rotation by angle theta
    qc.measure(0, 0)
    
    print("Parameterized circuit:")
    print(qc.draw(output='text'))
    
    # Bind different values
    angles = [0, np.pi/4, np.pi/2, np.pi]
    print("\nResults for different θ values:")
    for angle in angles:
        bound = qc.assign_parameters({theta: angle})
        counts = simulator.run(bound, shots=1000).result().get_counts()
        p1 = counts.get('1', 0) / 1000
        print(f"  θ={angle:.3f} rad ({np.degrees(angle):.0f}°): P(1)={p1:.3f}")

if __name__ == "__main__":
    basic_circuit_demo()
    statevector_analysis()
    transpilation_demo()
    noise_free_vs_noisy()
    parameter_circuits()
```

**To run:**
```bash
python day-12/qiskit_intro.py
```

---

## Summary

Qiskit is your primary tool for quantum programming. The core workflow is: build a QuantumCircuit, run it on AerSimulator, analyze the results. Statevector gives you the exact quantum state for debugging. Transpilation optimizes circuits for hardware. Parameterized circuits enable variational algorithms. With Qiskit solid, we're ready to implement real quantum algorithms starting tomorrow.
