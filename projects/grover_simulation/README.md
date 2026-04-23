# Grover's Algorithm Simulation

A production-quality implementation of Grover's search algorithm with full analysis.

## Features

- Supports arbitrary number of qubits (n)
- Supports multiple target states (M targets)
- Amplitude evolution tracking
- Noise sensitivity analysis
- Comparison plots

## How to Run

```bash
# Default: 3 qubits, target=5
python projects/grover_simulation/grover_full.py

# Custom: 4 qubits, targets 3 and 9
python projects/grover_simulation/grover_full.py --n 4 --targets 3 9
```

## What It Shows

1. Amplitude amplification over iterations
2. Final measurement distribution
3. How noise degrades success rate

## Key Formula

Optimal iterations = π/(4θ) where θ = arcsin(√(M/N))

For M=1 target in N items: ≈ π√N/4
