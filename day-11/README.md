# Day 11 — Linear Algebra for Quantum Computing

## What We're Covering Today

We've been using linear algebra concepts throughout this course. Today we formalize them — not to make things harder, but to give you the precise language that lets you read quantum computing papers, understand Qiskit's internals, and reason about algorithms rigorously.

---

## 1. The Full State Space Picture

An n-qubit quantum state lives in a **2^n-dimensional complex vector space** called a Hilbert space.

The computational basis states `|0...0⟩, |0...1⟩, ..., |1...1⟩` form an **orthonormal basis** for this space:
- **Orthogonal**: `⟨i|j⟩ = 0` for i ≠ j (different basis states are perpendicular)
- **Normal**: `⟨i|i⟩ = 1` (each basis state has unit length)

Any quantum state is a linear combination of basis states:
```
|ψ⟩ = Σᵢ αᵢ|i⟩    where Σᵢ |αᵢ|² = 1
```

---

## 2. Bra-Ket Notation

Dirac's bra-ket notation is the standard language of quantum mechanics:

| Symbol | Name | Meaning |
|---|---|---|
| `\|ψ⟩` | ket | column vector (quantum state) |
| `⟨ψ\|` | bra | row vector (conjugate transpose of ket) |
| `⟨φ\|ψ⟩` | bracket | inner product (complex number) |
| `\|φ⟩⟨ψ\|` | outer product | matrix (operator) |

### Inner Product

```
⟨φ|ψ⟩ = φ₀*ψ₀ + φ₁*ψ₁ + ...   (sum of conjugate-products)
```

The inner product gives:
- **Overlap** between states: `|⟨φ|ψ⟩|²` = probability of measuring |φ⟩ when in state |ψ⟩
- **Orthogonality**: `⟨0|1⟩ = 0` (|0⟩ and |1⟩ are orthogonal)
- **Normalization**: `⟨ψ|ψ⟩ = 1`

---

## 3. Operators and Matrices

A quantum gate is a **linear operator** — a function that maps quantum states to quantum states while preserving linearity.

Every linear operator on a finite-dimensional space can be represented as a matrix.

### Hermitian Operators

An operator H is **Hermitian** (or self-adjoint) if `H† = H` (conjugate transpose equals itself).

Hermitian operators represent **observables** — measurable physical quantities. Their eigenvalues are always real (which makes sense — measurement outcomes must be real numbers).

### Unitary Operators

An operator U is **unitary** if `U†U = UU† = I`.

Unitary operators represent **quantum gates**. They:
- Preserve inner products (and thus probabilities)
- Are always invertible: `U⁻¹ = U†`
- Correspond to rotations/reflections in Hilbert space

### Projection Operators

The operator `|0⟩⟨0|` is a projection onto the |0⟩ state:

```
|0⟩⟨0| = [1  0]   Applied to |ψ⟩ = α|0⟩ + β|1⟩:
          [0  0]
          
|0⟩⟨0||ψ⟩ = α|0⟩   (projects out the |0⟩ component)
```

Measurement in the computational basis uses projectors `|0⟩⟨0|` and `|1⟩⟨1|`.

---

## 4. Eigenvalues and Eigenvectors

For an operator M and state |v⟩:
```
M|v⟩ = λ|v⟩
```

|v⟩ is an **eigenvector** (eigenstate) with **eigenvalue** λ.

For quantum gates:
- X gate eigenstates: |+⟩ (eigenvalue +1) and |−⟩ (eigenvalue -1)
- Z gate eigenstates: |0⟩ (eigenvalue +1) and |1⟩ (eigenvalue -1)
- H gate eigenstates: cos(π/8)|0⟩ + sin(π/8)|1⟩ and similar

Eigenstates of a gate are unchanged by that gate (up to a global phase). This is why phase kickback works — the target qubit is in an eigenstate of the gate.

---

## 5. The Density Matrix

So far we've described **pure states** — states with a definite quantum state vector.

Real quantum systems are often in **mixed states** — statistical mixtures of pure states. These are described by a **density matrix** ρ:

```
ρ = Σᵢ pᵢ |ψᵢ⟩⟨ψᵢ|
```

Where pᵢ are classical probabilities (not quantum amplitudes).

Properties:
- `Tr(ρ) = 1` (trace equals 1)
- `ρ = ρ†` (Hermitian)
- `ρ ≥ 0` (positive semidefinite)
- Pure state: `ρ² = ρ` (idempotent)
- Mixed state: `Tr(ρ²) < 1`

The density matrix is essential for understanding noise and decoherence (Day 19).

---

## Key Takeaways

- Quantum states are vectors in a 2^n-dimensional complex Hilbert space
- Bra-ket notation: |ψ⟩ is a column vector, ⟨ψ| is its conjugate transpose
- Inner product ⟨φ|ψ⟩ gives overlap; |⟨φ|ψ⟩|² is a probability
- Quantum gates are unitary operators: U†U = I
- Observables are Hermitian operators with real eigenvalues
- Density matrices describe mixed states (needed for noise modeling)

---

## Code: Linear Algebra in Quantum Computing

```python
# day-11/linear_algebra.py
# Demonstrating linear algebra concepts in quantum computing

import numpy as np
from qiskit.quantum_info import Statevector, Operator, DensityMatrix

def demonstrate_inner_products():
    print("=== Inner Products ===\n")
    
    ket_0 = np.array([1, 0], dtype=complex)
    ket_1 = np.array([0, 1], dtype=complex)
    ket_plus = np.array([1, 1], dtype=complex) / np.sqrt(2)
    ket_minus = np.array([1, -1], dtype=complex) / np.sqrt(2)
    
    states = {'|0⟩': ket_0, '|1⟩': ket_1, '|+⟩': ket_plus, '|−⟩': ket_minus}
    
    print("Inner products ⟨φ|ψ⟩:")
    for name_a, a in states.items():
        for name_b, b in states.items():
            ip = np.dot(a.conj(), b)
            print(f"  ⟨{name_a[1:-1]}|{name_b[1:-1]}⟩ = {ip:.3f}")
    
    print("\nOrthogonal pairs have inner product = 0")
    print("Same state has inner product = 1 (normalized)")

def demonstrate_unitarity():
    print("\n=== Unitary Gates ===\n")
    
    gates = {
        'H': np.array([[1,1],[1,-1]], dtype=complex) / np.sqrt(2),
        'X': np.array([[0,1],[1,0]], dtype=complex),
        'Y': np.array([[0,-1j],[1j,0]], dtype=complex),
        'Z': np.array([[1,0],[0,-1]], dtype=complex),
        'S': np.array([[1,0],[0,1j]], dtype=complex),
    }
    
    for name, U in gates.items():
        product = U.conj().T @ U
        is_unitary = np.allclose(product, np.eye(2))
        det = np.linalg.det(U)
        print(f"  {name}: U†U=I? {is_unitary}, det={det:.3f}")

def demonstrate_eigenvalues():
    print("\n=== Eigenvalues and Eigenstates ===\n")
    
    gates = {
        'X': np.array([[0,1],[1,0]], dtype=complex),
        'Z': np.array([[1,0],[0,-1]], dtype=complex),
        'H': np.array([[1,1],[1,-1]], dtype=complex) / np.sqrt(2),
    }
    
    for name, M in gates.items():
        eigenvalues, eigenvectors = np.linalg.eig(M)
        print(f"{name} gate eigenvalues: {eigenvalues.round(3)}")
        for i, (val, vec) in enumerate(zip(eigenvalues, eigenvectors.T)):
            print(f"  Eigenstate {i+1}: {vec.round(3)} (eigenvalue {val:.3f})")
        print()

def demonstrate_density_matrix():
    print("=== Density Matrices ===\n")
    
    # Pure state |+⟩
    ket_plus = np.array([1, 1], dtype=complex) / np.sqrt(2)
    rho_pure = np.outer(ket_plus, ket_plus.conj())
    
    print("Pure state |+⟩:")
    print(f"  ρ = |+⟩⟨+| =\n{rho_pure.round(3)}")
    print(f"  Tr(ρ) = {np.trace(rho_pure).real:.3f}")
    print(f"  Tr(ρ²) = {np.trace(rho_pure @ rho_pure).real:.3f} (=1 for pure state)")
    
    # Mixed state: 50% |0⟩, 50% |1⟩
    ket_0 = np.array([1, 0], dtype=complex)
    ket_1 = np.array([0, 1], dtype=complex)
    rho_mixed = 0.5 * np.outer(ket_0, ket_0.conj()) + 0.5 * np.outer(ket_1, ket_1.conj())
    
    print("\nMixed state (50% |0⟩, 50% |1⟩):")
    print(f"  ρ =\n{rho_mixed.round(3)}")
    print(f"  Tr(ρ) = {np.trace(rho_mixed).real:.3f}")
    print(f"  Tr(ρ²) = {np.trace(rho_mixed @ rho_mixed).real:.3f} (<1 for mixed state)")
    
    print("\nKey difference: |+⟩ and the 50/50 mixture look the same when measured")
    print("in Z basis, but |+⟩ shows interference effects while the mixture doesn't.")

def demonstrate_projection():
    print("\n=== Projection Operators ===\n")
    
    # Projectors onto |0⟩ and |1⟩
    P0 = np.array([[1,0],[0,0]], dtype=complex)  # |0⟩⟨0|
    P1 = np.array([[0,0],[0,1]], dtype=complex)  # |1⟩⟨1|
    
    # Apply to |+⟩
    ket_plus = np.array([1, 1], dtype=complex) / np.sqrt(2)
    
    proj0 = P0 @ ket_plus
    proj1 = P1 @ ket_plus
    
    print(f"State |+⟩ = {ket_plus.round(3)}")
    print(f"P₀|+⟩ = {proj0.round(3)}  (|0⟩ component)")
    print(f"P₁|+⟩ = {proj1.round(3)}  (|1⟩ component)")
    print(f"P(0) = ||P₀|+⟩||² = {np.linalg.norm(proj0)**2:.3f}")
    print(f"P(1) = ||P₁|+⟩||² = {np.linalg.norm(proj1)**2:.3f}")

if __name__ == "__main__":
    demonstrate_inner_products()
    demonstrate_unitarity()
    demonstrate_eigenvalues()
    demonstrate_density_matrix()
    demonstrate_projection()
```

**To run:**
```bash
python day-11/linear_algebra.py
```

---

## Summary

Linear algebra is the mathematical backbone of quantum computing. Quantum states are vectors, gates are unitary matrices, measurements are projections, and observables are Hermitian operators. The density matrix extends this to mixed states — essential for understanding real hardware. With this foundation solid, we're ready to start using Qiskit properly tomorrow.
