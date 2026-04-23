# day-04/bloch_sphere.py
# Visualizing qubit states on the Bloch sphere

import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
import matplotlib.pyplot as plt

def state_to_bloch(alpha, beta):
    """
    Convert qubit amplitudes to Bloch sphere (x, y, z) coordinates.
    x = 2 Re(α* β),  y = 2 Im(α* β),  z = |α|² - |β|²
    """
    x = 2 * np.real(np.conj(alpha) * beta)
    y = 2 * np.imag(np.conj(alpha) * beta)
    z = abs(alpha)**2 - abs(beta)**2
    return [x, y, z]


def draw_bloch(ax, bloch_vec, title):
    """Draw a single Bloch sphere with a state vector."""
    u = np.linspace(0, 2*np.pi, 30)
    v = np.linspace(0, np.pi, 30)
    xs = np.outer(np.cos(u), np.sin(v))
    ys = np.outer(np.sin(u), np.sin(v))
    zs = np.outer(np.ones(np.size(u)), np.cos(v))
    ax.plot_wireframe(xs, ys, zs, color='lightblue', alpha=0.2, linewidth=0.5)
    
    # Axes
    for vec, col in [([1.3,0,0],'r'), ([0,1.3,0],'g'), ([0,0,1.3],'b')]:
        ax.quiver(0,0,0,*vec, color=col, alpha=0.4, arrow_length_ratio=0.1)
    
    # State vector
    ax.quiver(0,0,0,*bloch_vec, color='yellow', linewidth=2.5, arrow_length_ratio=0.15)
    
    ax.text(0, 0, 1.5, '|0⟩', fontsize=9, ha='center', color='white')
    ax.text(0, 0, -1.5, '|1⟩', fontsize=9, ha='center', color='white')
    ax.set_facecolor('#0f0f1a')
    ax.set_title(title, fontsize=9, color='white')
    ax.set_xlim([-1.5,1.5]); ax.set_ylim([-1.5,1.5]); ax.set_zlim([-1.5,1.5])


def visualize_key_states():
    states = {
        "|0⟩": [0, 0, 1],
        "|1⟩": [0, 0, -1],
        "|+⟩": [1, 0, 0],
        "|−⟩": [-1, 0, 0],
        "|i⟩": [0, 1, 0],
        "|−i⟩": [0, -1, 0],
    }
    
    fig = plt.figure(figsize=(14, 8), facecolor='#0f0f1a')
    fig.suptitle("Key Qubit States on the Bloch Sphere", fontsize=14, color='white')
    
    for i, (label, vec) in enumerate(states.items()):
        ax = fig.add_subplot(2, 3, i+1, projection='3d')
        draw_bloch(ax, vec, label)
    
    plt.tight_layout()
    plt.savefig('day-04/bloch_sphere_states.png', dpi=100, bbox_inches='tight',
                facecolor='#0f0f1a')
    plt.show()
    print("Saved: day-04/bloch_sphere_states.png")


def visualize_gate_rotations():
    print("\n=== Gate Rotations on Bloch Sphere ===\n")
    
    circuits = {
        "Start |0⟩": QuantumCircuit(1),
        "After X": (qc := QuantumCircuit(1), qc.x(0))[0],
        "After H": (qc := QuantumCircuit(1), qc.h(0))[0],
        "After H+Z": (qc := QuantumCircuit(1), qc.h(0), qc.z(0))[0],
    }
    
    for label, qc in circuits.items():
        sv = Statevector.from_instruction(qc)
        alpha, beta = sv.data[0], sv.data[1]
        bloch = state_to_bloch(alpha, beta)
        print(f"{label}:")
        print(f"  State: ({alpha:.3f})|0⟩ + ({beta:.3f})|1⟩")
        print(f"  Bloch: x={bloch[0]:.3f}, y={bloch[1]:.3f}, z={bloch[2]:.3f}\n")


if __name__ == "__main__":
    print("=== Bloch Sphere Demo ===\n")
    
    key_states = {
        "|0⟩": (1, 0),
        "|1⟩": (0, 1),
        "|+⟩": (1/np.sqrt(2), 1/np.sqrt(2)),
        "|−⟩": (1/np.sqrt(2), -1/np.sqrt(2)),
        "|i⟩": (1/np.sqrt(2), 1j/np.sqrt(2)),
    }
    
    print("Bloch vectors for key states:")
    for label, (a, b) in key_states.items():
        bloch = state_to_bloch(a, b)
        print(f"  {label}: x={bloch[0]:.3f}, y={bloch[1]:.3f}, z={bloch[2]:.3f}")
    
    visualize_gate_rotations()
    visualize_key_states()
