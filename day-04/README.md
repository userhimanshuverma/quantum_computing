# Day 4 — The Bloch Sphere

## What We're Covering Today

Yesterday we saw that a qubit state is described by two amplitudes. Today we'll learn the Bloch sphere — a geometric way to visualize every possible single-qubit state. It's one of the most useful mental models in quantum computing.

---

## 1. Why We Need a Better Visualization

A qubit state `|ψ⟩ = α|0⟩ + β|1⟩` has two complex numbers (α and β). Complex numbers each have two components (real and imaginary), so naively we'd need 4 real numbers to describe a qubit.

But two constraints reduce this:
1. Normalization: `|α|² + |β|² = 1` (removes one degree of freedom)
2. Global phase: multiplying the entire state by `e^(iφ)` doesn't change any measurement outcome (removes another degree of freedom)

After these reductions, a qubit state has exactly **2 real degrees of freedom**. We can represent it as a point on the surface of a sphere — the Bloch sphere.

---

## 2. The Bloch Sphere Geometry

```
         |0⟩ (North Pole)
          │
          │
    ──────┼────── (equator: superposition states)
          │
          │
         |1⟩ (South Pole)
```

More precisely:

```
                 z
                 │  |0⟩ (north pole)
                 │
                 │    θ (polar angle)
          ───────┼───────  y
                /│
               / │
              /  │
             x   |1⟩ (south pole)
```

Any qubit state can be written as:

```
|ψ⟩ = cos(θ/2)|0⟩ + e^(iφ) sin(θ/2)|1⟩
```

Where:
- `θ` (theta) is the polar angle from the north pole (0 to π)
- `φ` (phi) is the azimuthal angle around the equator (0 to 2π)

### Key Points on the Sphere

| State | θ | φ | Location |
|---|---|---|---|
| `\|0⟩` | 0 | any | North pole |
| `\|1⟩` | π | any | South pole |
| `\|+⟩ = (1/√2)(\|0⟩+\|1⟩)` | π/2 | 0 | +X axis |
| `\|−⟩ = (1/√2)(\|0⟩-\|1⟩)` | π/2 | π | -X axis |
| `\|i⟩ = (1/√2)(\|0⟩+i\|1⟩)` | π/2 | π/2 | +Y axis |
| `\|−i⟩ = (1/√2)(\|0⟩-i\|1⟩)` | π/2 | 3π/2 | -Y axis |

---

## 3. How Gates Move Points on the Sphere

Every single-qubit gate corresponds to a **rotation** of the Bloch sphere. This is a beautiful geometric picture:

- **X gate**: 180° rotation around the X axis (flips |0⟩ ↔ |1⟩)
- **Y gate**: 180° rotation around the Y axis
- **Z gate**: 180° rotation around the Z axis (flips phase)
- **H gate**: 180° rotation around the axis that bisects the X and Z axes (the (X+Z)/√2 direction). This maps |0⟩ → |+⟩ and |+⟩ → |0⟩.
- **S gate**: 90° rotation around the Z axis
- **T gate**: 45° rotation around the Z axis

This geometric view makes it intuitive why applying H twice returns to the original state — rotating 180° around any axis twice is a full 360° rotation, which is the identity (up to global phase).

---

## 4. What the Bloch Sphere Doesn't Show

The Bloch sphere is perfect for single qubits. But it doesn't extend to multiple qubits — entangled states of 2+ qubits cannot be visualized this way. For n qubits, you'd need a 2^(2n)-dimensional space.

This is a fundamental limitation of geometric intuition in quantum computing. The Bloch sphere is a tool for single-qubit intuition, not a complete picture of quantum mechanics.

---

## 5. Measurement in Bloch Sphere Terms

When you measure a qubit in the computational basis (the standard |0⟩/|1⟩ basis):
- The qubit collapses to the north pole (|0⟩) or south pole (|1⟩)
- The probability of each outcome depends on how close the state is to each pole
- A state at the equator (θ = π/2) is exactly 50/50

The closer to the north pole, the more likely you measure 0. The closer to the south pole, the more likely you measure 1.

---

## Key Takeaways

- The Bloch sphere represents every possible single-qubit state as a point on a unit sphere
- North pole = |0⟩, South pole = |1⟩, equator = superposition states
- Single-qubit gates are rotations of the Bloch sphere
- The two angles θ and φ fully describe a qubit state
- The Bloch sphere only works for single qubits — multi-qubit states are more complex
- Measurement collapses the state to north or south pole

---

## Code: Bloch Sphere Visualization

```python
# day-04/bloch_sphere.py
# Visualizing qubit states on the Bloch sphere using Qiskit

import numpy as np
from qiskit import QuantumCircuit
from qiskit.visualization import plot_bloch_vector, plot_bloch_multivector
from qiskit_aer import AerSimulator
from qiskit.quantum_info import Statevector
import matplotlib.pyplot as plt

def state_to_bloch(alpha, beta):
    """
    Convert qubit amplitudes to Bloch sphere coordinates (x, y, z).
    
    For state |ψ⟩ = α|0⟩ + β|1⟩:
    x = 2 * Re(α* β)
    y = 2 * Im(α* β)  
    z = |α|² - |β|²
    """
    x = 2 * np.real(np.conj(alpha) * beta)
    y = 2 * np.imag(np.conj(alpha) * beta)
    z = abs(alpha)**2 - abs(beta)**2
    return [x, y, z]


def visualize_key_states():
    """Plot the 6 key states on the Bloch sphere."""
    
    states = {
        "|0⟩ (North Pole)": [0, 0, 1],
        "|1⟩ (South Pole)": [0, 0, -1],
        "|+⟩ (+X axis)": [1, 0, 0],
        "|−⟩ (−X axis)": [-1, 0, 0],
        "|i⟩ (+Y axis)": [0, 1, 0],
        "|−i⟩ (−Y axis)": [0, -1, 0],
    }
    
    fig, axes = plt.subplots(2, 3, figsize=(12, 8),
                              subplot_kw={'projection': '3d'})
    fig.suptitle("Key Qubit States on the Bloch Sphere", fontsize=14)
    
    for ax, (label, bloch_vec) in zip(axes.flatten(), states.items()):
        # Draw sphere wireframe
        u = np.linspace(0, 2*np.pi, 30)
        v = np.linspace(0, np.pi, 30)
        xs = np.outer(np.cos(u), np.sin(v))
        ys = np.outer(np.sin(u), np.sin(v))
        zs = np.outer(np.ones(np.size(u)), np.cos(v))
        ax.plot_wireframe(xs, ys, zs, color='lightblue', alpha=0.2, linewidth=0.5)
        
        # Draw axes
        ax.quiver(0, 0, 0, 1.3, 0, 0, color='gray', alpha=0.5, arrow_length_ratio=0.1)
        ax.quiver(0, 0, 0, 0, 1.3, 0, color='gray', alpha=0.5, arrow_length_ratio=0.1)
        ax.quiver(0, 0, 0, 0, 0, 1.3, color='gray', alpha=0.5, arrow_length_ratio=0.1)
        
        # Draw state vector
        ax.quiver(0, 0, 0, bloch_vec[0], bloch_vec[1], bloch_vec[2],
                  color='red', linewidth=2, arrow_length_ratio=0.15)
        
        # Labels
        ax.text(0, 0, 1.4, '|0⟩', fontsize=9, ha='center')
        ax.text(0, 0, -1.4, '|1⟩', fontsize=9, ha='center')
        ax.set_title(label, fontsize=9)
        ax.set_xlim([-1.5, 1.5])
        ax.set_ylim([-1.5, 1.5])
        ax.set_zlim([-1.5, 1.5])
        ax.set_xlabel('X', fontsize=8)
        ax.set_ylabel('Y', fontsize=8)
        ax.set_zlabel('Z', fontsize=8)
    
    plt.tight_layout()
    plt.savefig('day-04/bloch_sphere_states.png', dpi=100, bbox_inches='tight')
    plt.show()
    print("Saved: day-04/bloch_sphere_states.png")


def visualize_gate_rotations():
    """Show how gates rotate the Bloch sphere vector."""
    
    print("\n=== Gate Rotations on Bloch Sphere ===\n")
    
    # Start with |0⟩ and apply different gates
    gates = {
        "Start: |0⟩": QuantumCircuit(1),
        "After X gate": None,
        "After H gate": None,
        "After H then Z": None,
    }
    
    # Build circuits
    qc_x = QuantumCircuit(1)
    qc_x.x(0)
    
    qc_h = QuantumCircuit(1)
    qc_h.h(0)
    
    qc_hz = QuantumCircuit(1)
    qc_hz.h(0)
    qc_hz.z(0)
    
    circuits = [QuantumCircuit(1), qc_x, qc_h, qc_hz]
    labels = ["Start: |0⟩", "After X gate", "After H gate", "After H then Z"]
    
    for label, qc in zip(labels, circuits):
        sv = Statevector.from_instruction(qc)
        alpha, beta = sv.data[0], sv.data[1]
        bloch = state_to_bloch(alpha, beta)
        print(f"{label}:")
        print(f"  State: ({alpha:.3f})|0⟩ + ({beta:.3f})|1⟩")
        print(f"  Bloch vector: x={bloch[0]:.3f}, y={bloch[1]:.3f}, z={bloch[2]:.3f}")
        print()


if __name__ == "__main__":
    print("=== Bloch Sphere Visualization ===\n")
    
    print("Computing Bloch vectors for key states:")
    key_states = {
        "|0⟩": (1, 0),
        "|1⟩": (0, 1),
        "|+⟩": (1/np.sqrt(2), 1/np.sqrt(2)),
        "|−⟩": (1/np.sqrt(2), -1/np.sqrt(2)),
        "|i⟩": (1/np.sqrt(2), 1j/np.sqrt(2)),
    }
    
    for label, (a, b) in key_states.items():
        bloch = state_to_bloch(a, b)
        print(f"  {label}: x={bloch[0]:.3f}, y={bloch[1]:.3f}, z={bloch[2]:.3f}")
    
    visualize_gate_rotations()
    visualize_key_states()
```

**To run:**
```bash
python day-04/bloch_sphere.py
```

---

## Interactive Simulation

Open `day-04/index.html` in your browser to explore the Bloch sphere interactively. You can rotate the sphere, move the state vector, and see how θ and φ angles correspond to different qubit states.

---

## Summary

The Bloch sphere gives us a geometric language for single-qubit states. Every state is a point on the sphere's surface. Every gate is a rotation. Measurement collapses the state to a pole. This geometric intuition will help you understand why quantum gates work the way they do — and tomorrow, we'll explore what happens when we actually measure a qubit.
