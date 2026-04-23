# day-02/qubit_state.py
# Simulating qubit states without Qiskit
# This builds intuition for what a qubit state actually is

import numpy as np
import matplotlib.pyplot as plt

class Qubit:
    """
    A simple qubit simulator.
    State is stored as a 2-component complex vector [alpha, beta].
    """
    
    def __init__(self, alpha=1.0, beta=0.0):
        """
        Initialize qubit with amplitudes alpha (for |0>) and beta (for |1>).
        Automatically normalizes the state.
        """
        state = np.array([alpha, beta], dtype=complex)
        norm = np.linalg.norm(state)
        if norm == 0:
            raise ValueError("Cannot create zero state")
        self.state = state / norm
    
    @property
    def alpha(self):
        return self.state[0]
    
    @property
    def beta(self):
        return self.state[1]
    
    @property
    def prob_0(self):
        return abs(self.alpha) ** 2
    
    @property
    def prob_1(self):
        return abs(self.beta) ** 2
    
    def measure(self):
        outcome = np.random.choice([0, 1], p=[self.prob_0, self.prob_1])
        if outcome == 0:
            self.state = np.array([1.0, 0.0], dtype=complex)
        else:
            self.state = np.array([0.0, 1.0], dtype=complex)
        return outcome
    
    def __str__(self):
        return (f"|ψ⟩ = ({self.alpha:.3f})|0⟩ + ({self.beta:.3f})|1⟩\n"
                f"  P(0) = {self.prob_0:.3f} = {self.prob_0*100:.1f}%\n"
                f"  P(1) = {self.prob_1:.3f} = {self.prob_1*100:.1f}%")


def demonstrate_measurement_statistics(qubit_alpha, qubit_beta, n_shots=1000):
    results = []
    for _ in range(n_shots):
        q = Qubit(qubit_alpha, qubit_beta)
        results.append(q.measure())
    
    count_0 = results.count(0)
    count_1 = results.count(1)
    
    print(f"\nMeasurement statistics over {n_shots} shots:")
    print(f"  Got |0⟩: {count_0} times ({count_0/n_shots*100:.1f}%)")
    print(f"  Got |1⟩: {count_1} times ({count_1/n_shots*100:.1f}%)")
    
    q_theory = Qubit(qubit_alpha, qubit_beta)
    print(f"\nTheoretical prediction:")
    print(f"  P(0) = {q_theory.prob_0*100:.1f}%")
    print(f"  P(1) = {q_theory.prob_1*100:.1f}%")
    return results


def plot_qubit_states():
    states = {
        "|0⟩": (1, 0),
        "|1⟩": (0, 1),
        "|+⟩ equal": (1/np.sqrt(2), 1/np.sqrt(2)),
        "75% |0⟩": (np.sqrt(0.75), np.sqrt(0.25)),
        "75% |1⟩": (np.sqrt(0.25), np.sqrt(0.75)),
    }
    
    fig, axes = plt.subplots(1, len(states), figsize=(15, 4))
    fig.suptitle("Qubit States — Measurement Probabilities", fontsize=14)
    
    for ax, (label, (a, b)) in zip(axes, states.items()):
        q = Qubit(a, b)
        bars = ax.bar(['|0⟩', '|1⟩'], [q.prob_0, q.prob_1],
                      color=['#4C72B0', '#DD8452'], edgecolor='black')
        ax.set_ylim(0, 1.1)
        ax.set_ylabel("Probability")
        ax.set_title(label, fontsize=10)
        for bar, prob in zip(bars, [q.prob_0, q.prob_1]):
            ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.02,
                   f'{prob*100:.0f}%', ha='center', va='bottom', fontsize=10)
    
    plt.tight_layout()
    plt.savefig('day-02/qubit_states.png', dpi=100, bbox_inches='tight')
    plt.show()
    print("Plot saved as day-02/qubit_states.png")


if __name__ == "__main__":
    print("=== Qubit State Demonstration ===\n")
    
    print("State |0⟩ (definitely 0):")
    print(Qubit(1, 0))
    
    print("\nState |1⟩ (definitely 1):")
    print(Qubit(0, 1))
    
    print("\nEqual superposition |+⟩:")
    print(Qubit(1/np.sqrt(2), 1/np.sqrt(2)))
    
    print("\nBiased state (75% chance of 0):")
    print(Qubit(np.sqrt(0.75), np.sqrt(0.25)))
    
    print("\n=== Measurement Statistics ===")
    demonstrate_measurement_statistics(1/np.sqrt(2), 1/np.sqrt(2), 1000)
    
    print("\n=== State Collapse After Measurement ===")
    q = Qubit(1/np.sqrt(2), 1/np.sqrt(2))
    print(f"Before: {q}")
    result = q.measure()
    print(f"Measured: {result}")
    print(f"After: {q}")
    
    plot_qubit_states()
