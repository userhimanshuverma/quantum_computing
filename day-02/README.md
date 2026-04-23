# Day 2 — What Is a Qubit?

## What We're Covering Today

Yesterday we saw why classical bits hit a wall. Today we meet the qubit — the fundamental unit of quantum information. We'll understand what it actually is, how it's physically realized, and how to represent it mathematically.

---

## 1. The Classical Bit vs The Qubit

A classical bit is like a light switch: it's either OFF (0) or ON (1). At any moment, it has a definite state.

A qubit is different. Before you measure it, a qubit exists in a **superposition** — a combination of both 0 and 1 simultaneously. The moment you measure it, it "collapses" to a definite 0 or 1.

But here's the crucial point: **superposition is not the same as randomness**. A random bit is just a bit we don't know yet. A qubit in superposition is genuinely in both states at once — and the way it's in both states (the specific combination) carries information that we can manipulate before measuring.

---

## 2. The Mathematical Representation

A qubit's state is written as:

```
|ψ⟩ = α|0⟩ + β|1⟩
```

Where:
- `|ψ⟩` (psi) is the qubit state
- `α` (alpha) is the amplitude for measuring 0
- `β` (beta) is the amplitude for measuring 1
- `|0⟩` and `|1⟩` are the two basis states

The amplitudes α and β are complex numbers (they can have imaginary parts). The key constraint is:

```
|α|² + |β|² = 1
```

This says: the probability of measuring 0 plus the probability of measuring 1 must equal 1 (100%). Makes sense — you have to get one or the other.

### Concrete Examples

**State |0⟩** — definitely 0:
```
α = 1, β = 0
|ψ⟩ = 1·|0⟩ + 0·|1⟩ = |0⟩
P(measuring 0) = |1|² = 1 = 100%
P(measuring 1) = |0|² = 0 = 0%
```

**State |1⟩** — definitely 1:
```
α = 0, β = 1
|ψ⟩ = 0·|0⟩ + 1·|1⟩ = |1⟩
P(measuring 0) = 0%
P(measuring 1) = 100%
```

**Equal superposition** — 50/50:
```
α = 1/√2 ≈ 0.707, β = 1/√2 ≈ 0.707
|ψ⟩ = (1/√2)|0⟩ + (1/√2)|1⟩
P(measuring 0) = (1/√2)² = 0.5 = 50%
P(measuring 1) = (1/√2)² = 0.5 = 50%
```

---

## 3. As a Vector

In the `prerequisites/` folder we covered vectors. A qubit state is a 2-component vector:

```
|0⟩ = [1]    |1⟩ = [0]
      [0]          [1]

|ψ⟩ = α|0⟩ + β|1⟩ = [α]
                     [β]
```

The equal superposition state:
```
|+⟩ = [1/√2]  ≈  [0.707]
      [1/√2]      [0.707]
```

This vector representation is how quantum computers actually track qubit states in simulation.

---

## 4. Physical Realizations of Qubits

A qubit is an abstract concept — any two-level quantum system can be a qubit. Here are the main physical implementations:

### Superconducting Qubits (IBM, Google)
- Tiny circuits cooled to near absolute zero (~15 millikelvin — colder than outer space)
- Two energy levels of the circuit act as |0⟩ and |1⟩
- Controlled with microwave pulses
- Advantage: can be manufactured with existing chip technology
- Disadvantage: requires extreme cooling, short coherence times

### Trapped Ion Qubits (IonQ, Honeywell)
- Individual atoms (ions) suspended in electromagnetic fields
- Two energy levels of the atom act as |0⟩ and |1⟩
- Controlled with laser pulses
- Advantage: very long coherence times, high fidelity
- Disadvantage: slower gate operations, harder to scale

### Photonic Qubits
- Individual photons (particles of light)
- Polarization states act as |0⟩ and |1⟩
- Advantage: room temperature operation, natural for communication
- Disadvantage: photons are hard to store and interact

### Topological Qubits (Microsoft, research)
- Based on exotic quasi-particles called Majorana fermions
- Theoretically much more resistant to errors
- Still largely experimental

For this course, we'll work with the abstract qubit model — the physics of the implementation doesn't change the algorithms.

---

## 5. Why Amplitudes Matter More Than Probabilities

Here's something subtle but important. You might think: "If I only care about measurement outcomes, why not just track probabilities instead of amplitudes?"

The answer is **interference**. Amplitudes can be negative (or complex), and when you combine quantum states, amplitudes can cancel each other out — just like waves.

```
Amplitude +0.5 + Amplitude -0.5 = 0   (destructive interference)
Amplitude +0.5 + Amplitude +0.5 = 1   (constructive interference)
```

If you only tracked probabilities (which are always positive), you'd lose this cancellation ability. Interference is the engine behind quantum speedups. We'll explore this deeply on Day 10.

---

## 6. The No-Cloning Theorem

One important property of qubits: **you cannot copy an unknown quantum state**.

In classical computing, copying a bit is trivial. In quantum computing, the laws of physics prevent you from making a perfect copy of an arbitrary qubit state. This is the **no-cloning theorem**.

Why? The proof follows directly from the linearity of quantum mechanics. Suppose a hypothetical cloning operation C could copy any state:

```
C|ψ⟩|0⟩ = |ψ⟩|ψ⟩   for any |ψ⟩
```

Apply this to two states |ψ⟩ and |φ⟩, then to their superposition (|ψ⟩ + |φ⟩)/√2:

```
C(|ψ⟩ + |φ⟩)|0⟩/√2 = (|ψ⟩|ψ⟩ + |φ⟩|φ⟩)/√2   (by linearity)
```

But cloning (|ψ⟩ + |φ⟩) should give (|ψ⟩ + |φ⟩)⊗(|ψ⟩ + |φ⟩)/√2, which expands to include cross terms |ψ⟩|φ⟩ and |φ⟩|ψ⟩. These two results are different — a contradiction. Therefore no such C can exist.

Note: this is *not* because measurement destroys superposition. You could measure first and then copy the classical result, but that only copies the measurement outcome, not the full quantum state (which includes the phase). The no-cloning theorem is deeper — it's a consequence of linearity itself.

This has profound implications:
- Quantum information cannot be perfectly copied
- Any eavesdropping on a quantum channel is detectable (the eavesdropper cannot copy qubits without disturbing them)
- Quantum error correction must work around this — it encodes information redundantly without copying

---

## Key Takeaways

- A qubit is a two-level quantum system described by a state vector `|ψ⟩ = α|0⟩ + β|1⟩`
- The amplitudes α and β are complex numbers; `|α|² + |β|²` must equal 1
- Probabilities come from squaring amplitudes: P(0) = |α|², P(1) = |β|²
- Superposition is not randomness — the specific amplitudes carry information
- Physical qubits exist (superconducting, trapped ion, photonic) but are fragile
- Amplitudes can interfere (cancel or reinforce) — this is what makes quantum algorithms powerful
- You cannot copy an unknown qubit state (no-cloning theorem)

---

## Code: Qubit State Simulation

```python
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
        # Store as complex numpy array
        state = np.array([alpha, beta], dtype=complex)
        
        # Normalize: ensure |alpha|^2 + |beta|^2 = 1
        norm = np.linalg.norm(state)
        if norm == 0:
            raise ValueError("Cannot create zero state")
        self.state = state / norm
    
    @property
    def alpha(self):
        """Amplitude for |0>"""
        return self.state[0]
    
    @property
    def beta(self):
        """Amplitude for |1>"""
        return self.state[1]
    
    @property
    def prob_0(self):
        """Probability of measuring |0>"""
        return abs(self.alpha) ** 2
    
    @property
    def prob_1(self):
        """Probability of measuring |1>"""
        return abs(self.beta) ** 2
    
    def measure(self):
        """
        Simulate a measurement.
        Returns 0 or 1 based on the probability distribution.
        After measurement, the state collapses.
        """
        outcome = np.random.choice([0, 1], p=[self.prob_0, self.prob_1])
        # Collapse the state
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
    """
    Show that repeated measurements match the predicted probabilities.
    This is how real quantum computers work — you run the circuit many times.
    """
    results = []
    for _ in range(n_shots):
        # Create a fresh qubit each time (measurement collapses state)
        q = Qubit(qubit_alpha, qubit_beta)
        results.append(q.measure())
    
    count_0 = results.count(0)
    count_1 = results.count(1)
    
    print(f"\nMeasurement statistics over {n_shots} shots:")
    print(f"  Got |0⟩: {count_0} times ({count_0/n_shots*100:.1f}%)")
    print(f"  Got |1⟩: {count_1} times ({count_1/n_shots*100:.1f}%)")
    
    # Theoretical prediction
    q_theory = Qubit(qubit_alpha, qubit_beta)
    print(f"\nTheoretical prediction:")
    print(f"  P(0) = {q_theory.prob_0*100:.1f}%")
    print(f"  P(1) = {q_theory.prob_1*100:.1f}%")
    
    return results


def plot_qubit_states():
    """Visualize different qubit states as probability bars."""
    states = {
        "|0⟩ (definitely 0)": (1, 0),
        "|1⟩ (definitely 1)": (0, 1),
        "|+⟩ (equal superposition)": (1/np.sqrt(2), 1/np.sqrt(2)),
        "Biased toward 0 (75%)": (np.sqrt(0.75), np.sqrt(0.25)),
        "Biased toward 1 (75%)": (np.sqrt(0.25), np.sqrt(0.75)),
    }
    
    fig, axes = plt.subplots(1, len(states), figsize=(15, 4))
    fig.suptitle("Qubit States — Measurement Probabilities", fontsize=14)
    
    for ax, (label, (a, b)) in zip(axes, states.items()):
        q = Qubit(a, b)
        bars = ax.bar(['|0⟩', '|1⟩'], [q.prob_0, q.prob_1], 
                      color=['#4C72B0', '#DD8452'], edgecolor='black')
        ax.set_ylim(0, 1.1)
        ax.set_ylabel("Probability")
        ax.set_title(label, fontsize=9)
        # Add percentage labels on bars
        for bar, prob in zip(bars, [q.prob_0, q.prob_1]):
            ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.02,
                   f'{prob*100:.0f}%', ha='center', va='bottom', fontsize=10)
    
    plt.tight_layout()
    plt.savefig('day-02/qubit_states.png', dpi=100, bbox_inches='tight')
    plt.show()
    print("\nPlot saved as day-02/qubit_states.png")


if __name__ == "__main__":
    print("=== Qubit State Demonstration ===\n")
    
    # State |0> — definitely 0
    print("State |0⟩ (definitely 0):")
    q0 = Qubit(1, 0)
    print(q0)
    
    print("\nState |1⟩ (definitely 1):")
    q1 = Qubit(0, 1)
    print(q1)
    
    print("\nEqual superposition |+⟩:")
    q_plus = Qubit(1/np.sqrt(2), 1/np.sqrt(2))
    print(q_plus)
    
    print("\nBiased state (75% chance of 0):")
    q_biased = Qubit(np.sqrt(0.75), np.sqrt(0.25))
    print(q_biased)
    
    # Demonstrate measurement statistics
    print("\n=== Measurement Statistics ===")
    print("Running 1000 measurements on equal superposition state...")
    demonstrate_measurement_statistics(1/np.sqrt(2), 1/np.sqrt(2), 1000)
    
    # Show that measurement collapses the state
    print("\n=== State Collapse After Measurement ===")
    q = Qubit(1/np.sqrt(2), 1/np.sqrt(2))
    print(f"Before measurement: {q}")
    result = q.measure()
    print(f"\nMeasured: {result}")
    print(f"After measurement: {q}")
    print("(State has collapsed — no longer in superposition)")
    
    # Plot
    print("\n=== Generating Visualization ===")
    plot_qubit_states()
