# Linear Algebra Basics for Quantum Computing

You don't need to be a mathematician to understand quantum computing. But quantum computing does use a specific mathematical language — linear algebra — to describe what's happening. This document covers exactly what you need, explained from scratch.

---

## 1. Vectors — Representing State

A vector is just an ordered list of numbers. In quantum computing, vectors represent the state of a qubit.

```
|v⟩ = [a]
      [b]
```

This is a column vector with two components. The funny brackets `|v⟩` are called "Dirac notation" or "bra-ket notation" — it's just a convention physicists use to label quantum states.

**Why it matters:** A qubit's state is represented as a 2-component vector. The numbers in the vector tell us the probability amplitudes of measuring 0 or 1.

### Example

```
|0⟩ = [1]    ← This represents the state "definitely 0"
      [0]

|1⟩ = [0]    ← This represents the state "definitely 1"
      [1]
```

A qubit in superposition might look like:

```
|ψ⟩ = [0.707]   ← equal chance of measuring 0 or 1
      [0.707]
```

---

## 2. Vector Addition

You add vectors component by component:

```
[a]   [c]   [a+c]
[b] + [d] = [b+d]
```

**Why it matters:** Quantum states can be combined (superposed) by adding their vectors.

---

## 3. Scalar Multiplication

Multiply every component by a number:

```
    [a]   [2a]
2 × [b] = [2b]
```

---

## 4. Vector Length (Norm)

The length (or norm) of a vector is:

```
|v| = sqrt(a² + b²)
```

**Why it matters:** In quantum mechanics, the norm of a state vector must always equal 1. This is the "normalization" condition — it ensures probabilities add up to 100%.

### Example

```
|ψ⟩ = [0.707]
      [0.707]

|ψ| = sqrt(0.707² + 0.707²) = sqrt(0.5 + 0.5) = sqrt(1) = 1  ✓
```

---

## 5. Matrices — Representing Operations

A matrix is a rectangular grid of numbers. In quantum computing, matrices represent operations (gates) applied to qubits.

```
M = [a  b]
    [c  d]
```

This is a 2×2 matrix. Quantum gates on a single qubit are always 2×2 matrices.

---

## 6. Matrix-Vector Multiplication

This is how a gate transforms a qubit state:

```
[a  b]   [x]   [ax + by]
[c  d] × [y] = [cx + dy]
```

**Why it matters:** Applying a quantum gate to a qubit = multiplying the gate's matrix by the qubit's state vector.

### Example — The X Gate (Quantum NOT)

```
X = [0  1]
    [1  0]

X|0⟩ = [0  1] × [1] = [0×1 + 1×0] = [0] = |1⟩
       [1  0]   [0]   [1×1 + 0×0]   [1]
```

The X gate flips |0⟩ to |1⟩. Just like a classical NOT gate.

---

## 7. The Hadamard Gate — Creating Superposition

```
H = (1/√2) × [1   1]
              [1  -1]

H|0⟩ = (1/√2) × [1   1] × [1] = (1/√2) × [1] = [1/√2]
                 [1  -1]   [0]             [1]   [1/√2]
```

This puts a qubit into equal superposition. We'll use this constantly.

---

## 8. Complex Numbers (Brief)

Quantum amplitudes can be complex numbers — numbers with a "real" part and an "imaginary" part:

```
z = a + bi    where i = sqrt(-1)
```

**Why it matters:** The imaginary part enables interference — the key mechanism behind quantum speedups.

For now, just know:
- Complex numbers have a magnitude: `|z| = sqrt(a² + b²)`
- The probability of a measurement outcome = `|amplitude|²`

---

## 9. Tensor Products — Combining Qubits

When you have two qubits, their combined state is described by a tensor product (written ⊗).

```
|0⟩ ⊗ |0⟩ = [1] ⊗ [1] = [1×1]   [1]
             [0]   [0]   [1×0] = [0]
                         [0×1]   [0]
                         [0×0]   [0]
```

Two qubits → 4-component vector. Three qubits → 8-component vector. N qubits → 2^N components.

**This exponential growth is why quantum computers can represent enormous state spaces.**

---

## 10. Inner Product (Dot Product)

The inner product of two vectors tells us how "similar" they are:

```
⟨u|v⟩ = u₁*v₁ + u₂*v₂    (for real numbers)
```

In Dirac notation, `⟨u|` is the "bra" (row vector) and `|v⟩` is the "ket" (column vector).

**Why it matters:** Used to calculate measurement probabilities.

---

## Quick Reference Table

| Concept | What It Is | Why It Matters |
|---|---|---|
| Vector | List of numbers | Represents qubit state |
| Matrix | Grid of numbers | Represents quantum gate |
| Norm = 1 | Vector length equals 1 | Probabilities sum to 100% |
| Matrix × Vector | Gate applied to qubit | How gates transform states |
| Tensor product | Combining vectors | Combining multiple qubits |
| Complex numbers | Numbers with imaginary part | Enable interference |

---

## You're Ready

That's genuinely all the math you need to follow this course. We'll introduce each concept again in context when it appears. You don't need to memorize any of this — just know it exists and refer back here when needed.
