# 21 Days of Quantum Computing

> From zero to quantum — a structured, hands-on learning journey.

---

## Who This Is For

This repository is for anyone who wants to genuinely understand quantum computing — not just the buzzwords, but the real ideas underneath. You don't need a physics degree. You don't need advanced math. You need curiosity and about 45–60 minutes per day.

If you can write basic Python and remember a little high school math, you're ready.

---

## What You Will Learn

By the end of 21 days, you will:

- Understand what a qubit actually is (and why it's different from a classical bit)
- Build intuition for superposition, entanglement, and interference
- Simulate quantum circuits using Python and Qiskit
- Understand how Grover's and Shor's algorithms work (and why they matter)
- Know the real limitations of quantum hardware today
- Build small working quantum programs

---

## How to Use This Repo

Each day is a self-contained folder (`day-01/`, `day-02/`, etc.) with:

- A `README.md` — the main lesson (read this first)
- Python code files — runnable simulations and examples
- HTML/CSS/JS simulations — interactive visualizations (open in browser)

**Recommended daily routine:**
1. Read the day's `README.md` fully before touching any code
2. Run the Python examples and observe the output
3. Open the HTML simulation (if present) and interact with it
4. Re-read the Key Takeaways section
5. Try modifying the code — break things, see what happens

---

## Prerequisites

You need:
- Python 3.8+ installed
- Basic Python familiarity (variables, loops, functions)
- Qiskit installed: `pip install qiskit qiskit-aer matplotlib`

You do NOT need:
- Physics background
- Linear algebra (we cover what you need in `prerequisites/`)
- Prior quantum computing knowledge

---

## Visual Roadmap

```
PHASE 1 — Foundations (Days 1–5)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Day 01 │ Classical vs Quantum Computing
Day 02 │ What Is a Qubit?
Day 03 │ Superposition ← [Interactive Simulation]
Day 04 │ The Bloch Sphere ← [Interactive Simulation]
Day 05 │ Measurement & Probability

PHASE 2 — Quantum Mechanics for Computing (Days 6–12)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Day 06 │ Multi-Qubit Systems
Day 07 │ Entanglement ← [Interactive Simulation]
Day 08 │ Quantum Gates
Day 09 │ Quantum Circuits ← [Interactive Simulation]
Day 10 │ Interference
Day 11 │ Linear Algebra for Quantum Computing
Day 12 │ Qiskit Introduction

PHASE 3 — Quantum Algorithms (Days 13–17)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Day 13 │ Deutsch-Jozsa Algorithm
Day 14 │ Grover's Algorithm ← [Interactive Simulation]
Day 15 │ Quantum Fourier Transform
Day 16 │ Shor's Algorithm (Intuitive)
Day 17 │ Quantum Advantage — What It Really Means

PHASE 4 — Real World (Days 18–21)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Day 18 │ Quantum Hardware
Day 19 │ Noise & Decoherence
Day 20 │ Quantum Error Correction
Day 21 │ Final Project — Putting It All Together
```

---

## Why Quantum Computing Matters (Realistic View)

Quantum computing is not magic. It won't solve every problem faster. But for specific problem types — simulating molecules, breaking certain encryption schemes, searching unsorted databases — it offers a fundamentally different computational approach that classical computers cannot efficiently replicate.

Here's what's real today (2024):
- Quantum computers exist but are small and noisy
- We're in the "NISQ era" (Noisy Intermediate-Scale Quantum)
- Practical quantum advantage for real-world problems is still years away
- The field is advancing rapidly — understanding it now puts you ahead

Here's what's genuinely exciting:
- Drug discovery: simulating molecular interactions at quantum scale
- Cryptography: both breaking and building quantum-safe encryption
- Optimization: logistics, finance, materials science
- Machine learning: quantum-enhanced algorithms (still early research)

This course will give you the foundation to follow — and contribute to — these developments.

---

## Repository Structure

```
quantum-computing-21-days/
├── README.md                    ← You are here
├── prerequisites/
│   └── linear_algebra_basics.md ← Math you need (explained simply)
├── day-01/ through day-21/      ← Daily lessons
├── projects/
│   ├── grover_simulation/       ← Full Grover's algorithm project
│   └── basic_circuit_simulator/ ← Build your own mini simulator
└── assets/
    ├── images/
    └── diagrams/
```

---

## A Note on Learning

Quantum computing is genuinely counterintuitive. When something doesn't click immediately, that's normal — it means you're engaging with a real idea, not a simplified cartoon of one. Sit with the confusion. Re-read. Run the code. The intuition builds gradually.

Let's begin.
