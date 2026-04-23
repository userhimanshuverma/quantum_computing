# Basic Circuit Simulator

A quantum circuit simulator built from scratch in pure Python/NumPy. No Qiskit required.

This project shows you exactly what happens under the hood when you run a quantum circuit.

## What It Implements

- `QuantumState`: n-qubit statevector with complex amplitudes
- Single-qubit gate application (H, X, Y, Z, S, T)
- CNOT gate
- Single-qubit and full measurement with state collapse
- `QuantumCircuit`: fluent API for building circuits

## How to Run

```bash
python projects/basic_circuit_simulator/simulator.py
```

## Key Learning

By building this simulator, you see:
- A quantum state is literally a complex vector of length 2^n
- Applying a gate is matrix-vector multiplication
- Measurement samples from the probability distribution and collapses the state
- CNOT swaps amplitudes between pairs of basis states

## Extending It

Try adding:
- Controlled-Z gate
- Toffoli (CCNOT) gate
- Noise (randomly apply X or Z with probability p)
- Visualization of the statevector
