# Day 20 — Quantum Error Correction

## What We're Covering Today

Quantum error correction (QEC) is what separates NISQ devices from fault-tolerant quantum computers. It's the key technology that will unlock the full power of quantum computing. Today we understand why it's hard, how it works, and what the path forward looks like.

---

## 1. Why Classical Error Correction Doesn't Work

Classical error correction is simple: copy the bit multiple times and take a majority vote.
```
0 → 000   (encode)
If one bit flips: 010 → majority vote → 0  (correct)
```

Quantum error correction faces three fundamental obstacles:

**No-cloning theorem**: You cannot copy an unknown quantum state. The proof follows from linearity — any operation that copies two orthogonal states cannot correctly copy their superposition. So you can't use the classical "make copies, take majority vote" strategy directly.

**Measurement destroys superposition**: Checking for errors by measuring the qubit collapses its state. You'd destroy the very information you're trying to protect.

**Continuous errors**: Quantum errors are continuous — a qubit can be rotated by any arbitrary angle, not just flipped. This seems to make error correction harder than the classical case.

Despite these obstacles, quantum error correction is possible — and the third obstacle turns out to be a red herring.

### The Digitization of Errors — The Key Insight

Here's the surprising fact that makes QEC work: **even though errors are continuous, you only need to correct a discrete set of them**.

When you measure an error syndrome, the act of measurement projects the error onto a discrete set of possibilities (no error, X error, Z error, Y error). Even if the actual physical error was a tiny rotation, the syndrome measurement collapses it to one of these discrete cases. You then correct that discrete error exactly.

This is why QEC works despite continuous errors — measurement discretizes them for you.

---

## 2. The Key Insight: Measure Syndromes, Not States

The trick is to measure **error syndromes** — information about what error occurred — without measuring the logical qubit's state.

This is done by measuring **stabilizers**: operators that commute with the logical qubit operators but anticommute with errors.

If no error: stabilizer measurement gives +1
If error occurred: stabilizer measurement gives -1

The syndrome (pattern of +1/-1 measurements) tells you what error happened, without revealing the logical qubit's state.

---

## 3. The 3-Qubit Bit Flip Code

The simplest quantum error correcting code. Protects against single bit flip errors.

**Encoding**: Encode 1 logical qubit into 3 physical qubits:
```
|0⟩_L = |000⟩
|1⟩_L = |111⟩
α|0⟩ + β|1⟩ → α|000⟩ + β|111⟩
```

**Error detection**: Measure the stabilizers Z₀Z₁ and Z₁Z₂ using ancilla qubits:
```
Z₀Z₁ = +1 means qubits 0 and 1 agree
Z₀Z₁ = -1 means qubits 0 and 1 disagree (one has flipped)
```

**Syndrome table** (using 0-indexed qubits):
```
Z₀Z₁  Z₁Z₂  Error
 +1    +1    No error
 -1    +1    Qubit 0 flipped
 -1    -1    Qubit 1 flipped
 +1    -1    Qubit 2 flipped
```

**Correction**: Apply X to the identified qubit.

This code protects against any single bit flip, but NOT against phase flip errors.

---

## 4. The 3-Qubit Phase Flip Code

Protects against single phase flip errors:
```
|0⟩_L = |+⟩|+⟩|+⟩ = (1/√2)(|0⟩+|1⟩)⊗³
|1⟩_L = |−⟩|−⟩|−⟩ = (1/√2)(|0⟩-|1⟩)⊗³
```

Detect phase flips by measuring X₁X₂ and X₂X₃.

---

## 5. The Shor Code — First Full QEC Code

Peter Shor's 9-qubit code (1995) protects against ANY single-qubit error (bit flip, phase flip, or both).

It concatenates the bit flip and phase flip codes:
- Encode 1 logical qubit into 9 physical qubits
- Can correct any single-qubit error

This was the first proof that quantum error correction is possible.

---

## 6. The Surface Code — Current Best Hope

The **surface code** is the leading candidate for fault-tolerant quantum computing:
- Qubits arranged in a 2D grid
- Only nearest-neighbor interactions needed
- High error threshold (~1% per gate — achievable with current hardware)
- Logical qubit encoded in a d×d grid of physical qubits
- Can correct errors up to weight d/2

**The overhead**: To get one logical qubit with error rate 10^-15, you need roughly 1000 physical qubits with 0.1% error rate.

This is why fault-tolerant quantum computing requires millions of physical qubits.

---

## 7. The Fault-Tolerance Threshold

There's a critical error rate below which quantum error correction works:

```
If physical error rate < threshold:
    Adding more error correction reduces logical error rate
    
If physical error rate > threshold:
    Adding more error correction makes things worse
```

For the surface code, the threshold is ~1%. Current superconducting qubits achieve ~0.1-0.5% — we're approaching the threshold.

---

## Key Takeaways

- Classical error correction doesn't work for qubits (no-cloning theorem, measurement collapse)
- QEC measures error syndromes without disturbing the logical qubit
- Continuous errors are discretized by syndrome measurement — this is what makes QEC possible
- 3-qubit bit flip code: simplest example, protects against bit flips only
- Shor's 9-qubit code: first full QEC code, protects against any single error
- Surface code: leading practical approach, ~1000 physical qubits per logical qubit
- Fault-tolerance threshold: ~1% for surface code — current hardware is close
- Fault-tolerant quantum computing requires millions of physical qubits

---

## Code: Quantum Error Correction

```python
# day-20/error_correction.py
# Implementing the 3-qubit bit flip code

from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, depolarizing_error
import numpy as np

simulator = AerSimulator()

def encode_bit_flip(qc, logical_qubit, ancilla_qubits):
    """
    Encode 1 logical qubit into 3 physical qubits.
    |0⟩ → |000⟩, |1⟩ → |111⟩
    
    logical_qubit: index of the qubit to encode
    ancilla_qubits: list of 2 ancilla qubit indices
    """
    qc.cx(logical_qubit, ancilla_qubits[0])
    qc.cx(logical_qubit, ancilla_qubits[1])

def measure_syndrome(qc, data_qubits, syndrome_qubits, classical_bits):
    """
    Measure error syndromes without measuring the logical qubit.
    
    Syndrome qubit 0: measures Z₁Z₂ (do qubits 0 and 1 agree?)
    Syndrome qubit 1: measures Z₂Z₃ (do qubits 1 and 2 agree?)
    """
    # Syndrome 0: Z₁Z₂
    qc.cx(data_qubits[0], syndrome_qubits[0])
    qc.cx(data_qubits[1], syndrome_qubits[0])
    
    # Syndrome 1: Z₂Z₃
    qc.cx(data_qubits[1], syndrome_qubits[1])
    qc.cx(data_qubits[2], syndrome_qubits[1])
    
    # Measure syndromes
    qc.measure(syndrome_qubits[0], classical_bits[0])
    qc.measure(syndrome_qubits[1], classical_bits[1])

def correct_error(qc, data_qubits, syndrome_bits):
    """
    Apply correction based on syndrome measurement.
    Syndrome 00: no error
    Syndrome 10: qubit 0 flipped → apply X to qubit 0
    Syndrome 11: qubit 1 flipped → apply X to qubit 1
    Syndrome 01: qubit 2 flipped → apply X to qubit 2
    """
    # Classically controlled corrections
    with qc.if_test((syndrome_bits[0], 1)):
        with qc.if_test((syndrome_bits[1], 0)):
            qc.x(data_qubits[0])   # Syndrome 10: fix qubit 0
    
    with qc.if_test((syndrome_bits[0], 1)):
        with qc.if_test((syndrome_bits[1], 1)):
            qc.x(data_qubits[1])   # Syndrome 11: fix qubit 1
    
    with qc.if_test((syndrome_bits[0], 0)):
        with qc.if_test((syndrome_bits[1], 1)):
            qc.x(data_qubits[2])   # Syndrome 01: fix qubit 2

def three_qubit_bit_flip_demo():
    """
    Demonstrate the 3-qubit bit flip code.
    """
    print("=== 3-Qubit Bit Flip Code ===\n")
    
    # Qubits: 0,1,2 = data; 3,4 = syndrome ancillas
    # Classical bits: 0,1 = syndrome; 2 = final measurement
    
    for initial_state, error_qubit in [
        ('|0⟩', None),    # No error
        ('|0⟩', 0),       # Error on qubit 0
        ('|0⟩', 1),       # Error on qubit 1
        ('|0⟩', 2),       # Error on qubit 2
        ('|1⟩', 1),       # |1⟩ with error on qubit 1
    ]:
        qc = QuantumCircuit(5, 3)
        
        # Prepare initial state
        if initial_state == '|1⟩':
            qc.x(0)
        
        # Encode
        encode_bit_flip(qc, 0, [1, 2])
        qc.barrier()
        
        # Inject error (simulate noise)
        if error_qubit is not None:
            qc.x(error_qubit)
        qc.barrier()
        
        # Measure syndrome
        from qiskit import ClassicalRegister
        syndrome_cr = qc.cregs[0]
        measure_syndrome(qc, [0, 1, 2], [3, 4], [0, 1])
        qc.barrier()
        
        # Correct
        correct_error(qc, [0, 1, 2], [syndrome_cr[0], syndrome_cr[1]])
        qc.barrier()
        
        # Decode: measure logical qubit (qubit 0)
        qc.measure(0, 2)
        
        counts = simulator.run(qc, shots=1000).result().get_counts()
        
        # Extract logical qubit result (bit 2 = rightmost in Qiskit)
        logical_0 = sum(v for k, v in counts.items() if k[0] == '0')
        logical_1 = sum(v for k, v in counts.items() if k[0] == '1')
        
        error_str = f"error on q{error_qubit}" if error_qubit is not None else "no error"
        expected = '0' if initial_state == '|0⟩' else '1'
        success = (logical_0 > logical_1) == (expected == '0')
        
        print(f"Initial {initial_state}, {error_str}:")
        print(f"  Logical |0⟩: {logical_0/10:.1f}%, Logical |1⟩: {logical_1/10:.1f}%")
        print(f"  Correction {'✓' if success else '✗'}\n")

def compare_with_without_qec():
    """
    Compare error rates with and without quantum error correction.
    """
    print("=== QEC vs No QEC ===\n")
    
    error_rates = [0.001, 0.005, 0.01, 0.05, 0.1]
    
    print(f"{'Error rate':>12} {'No QEC':>10} {'With QEC':>12} {'Improvement':>14}")
    print("-" * 52)
    
    for p in error_rates:
        # Without QEC: single qubit with error rate p
        no_qec_error = p
        
        # With 3-qubit code: error only if 2+ qubits fail
        # P(2 errors) = C(3,2) * p^2 * (1-p) = 3p^2(1-p)
        # P(3 errors) = p^3
        with_qec_error = 3 * p**2 * (1-p) + p**3
        
        improvement = no_qec_error / with_qec_error if with_qec_error > 0 else float('inf')
        
        print(f"{p:>12.3f} {no_qec_error:>10.4f} {with_qec_error:>12.6f} {improvement:>13.1f}x")
    
    print("\nQEC helps when p < 0.5 (threshold for 3-qubit code)")
    print("Surface code threshold: ~1% — much more practical")

if __name__ == "__main__":
    three_qubit_bit_flip_demo()
    compare_with_without_qec()
    
    print("\n=== Path to Fault-Tolerant QC ===\n")
    print("Current state (2024):")
    print("  Physical qubit error rate: ~0.1-0.5%")
    print("  Surface code threshold: ~1%")
    print("  Physical qubits per logical qubit: ~1000")
    print("  Logical qubits needed for Shor (RSA-2048): ~4000")
    print("  Physical qubits needed: ~4,000,000")
    print("  Current largest processors: ~1000 physical qubits")
    print("\nWe need ~4000x more qubits at current error rates.")
    print("Progress is rapid — but fault-tolerant QC is still years away.")
```

**To run:**
```bash
python day-20/error_correction.py
```

---

## Summary

Quantum error correction is the key to unlocking fault-tolerant quantum computing. It works by encoding logical qubits across multiple physical qubits and measuring error syndromes without disturbing the logical state. The 3-qubit bit flip code is the simplest example; the surface code is the leading practical approach. We need ~1000 physical qubits per logical qubit, and millions of physical qubits for practically useful algorithms. We're not there yet — but the path is clear.
