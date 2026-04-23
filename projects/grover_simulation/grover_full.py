# projects/grover_simulation/grover_full.py
# Production-quality Grover's algorithm with full analysis

import numpy as np
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, depolarizing_error
from qiskit.quantum_info import Statevector
import matplotlib.pyplot as plt
import argparse

simulator = AerSimulator()

def grover_oracle(n, targets):
    """Oracle that marks multiple target states."""
    qc = QuantumCircuit(n)
    for target in targets:
        bits = format(target, f'0{n}b')
        for i, b in enumerate(reversed(bits)):
            if b == '0': qc.x(i)
        if n == 1: qc.z(0)
        elif n == 2: qc.cz(0, 1)
        else:
            qc.h(n-1); qc.mcx(list(range(n-1)), n-1); qc.h(n-1)
        for i, b in enumerate(reversed(bits)):
            if b == '0': qc.x(i)
    return qc

def grover_diffusion(n):
    qc = QuantumCircuit(n)
    for i in range(n): qc.h(i)
    for i in range(n): qc.x(i)
    if n == 1: qc.z(0)
    elif n == 2: qc.cz(0, 1)
    else:
        qc.h(n-1); qc.mcx(list(range(n-1)), n-1); qc.h(n-1)
    for i in range(n): qc.x(i)
    for i in range(n): qc.h(i)
    return qc

def optimal_iterations(N, M):
    """Optimal iterations for M targets in N items."""
    theta = np.arcsin(np.sqrt(M / N))
    return max(1, round(np.pi / (4 * theta)))

def run_grover(n, targets, iters=None, shots=1000, noise_level=0.0):
    N = 2**n
    M = len(targets)
    if iters is None:
        iters = optimal_iterations(N, M)
    
    qc = QuantumCircuit(n, n)
    for i in range(n): qc.h(i)
    oracle = grover_oracle(n, targets)
    diffusion = grover_diffusion(n)
    for _ in range(iters):
        qc.compose(oracle, inplace=True)
        qc.compose(diffusion, inplace=True)
    qc.measure_all()
    
    if noise_level > 0:
        nm = NoiseModel()
        nm.add_all_qubit_quantum_error(depolarizing_error(noise_level, 1), ['h','x'])
        nm.add_all_qubit_quantum_error(depolarizing_error(noise_level*2, 2), ['cx'])
        sim = AerSimulator(noise_model=nm)
    else:
        sim = simulator
    
    counts = sim.run(qc, shots=shots).result().get_counts()
    success = sum(counts.get(format(t, f'0{n}b'), 0) for t in targets) / shots
    return counts, iters, success

def full_analysis(n=3, targets=None):
    if targets is None:
        targets = [5]
    
    N = 2**n
    M = len(targets)
    opt = optimal_iterations(N, M)
    
    print(f"Grover's Algorithm Analysis")
    print(f"  n={n} qubits, N={N} items, M={M} targets, optimal iters={opt}\n")
    
    # Amplitude evolution
    probs_history = []
    for iters in range(opt + 4):
        qc = QuantumCircuit(n)
        for i in range(n): qc.h(i)
        for _ in range(iters):
            qc.compose(grover_oracle(n, targets), inplace=True)
            qc.compose(grover_diffusion(n), inplace=True)
        sv = Statevector.from_instruction(qc)
        p = sum(abs(sv.data[t])**2 for t in targets)
        probs_history.append(p)
    
    # Noise sweep
    noise_levels = [0, 0.001, 0.005, 0.01, 0.02, 0.05]
    noise_success = []
    for nl in noise_levels:
        _, _, s = run_grover(n, targets, opt, shots=500, noise_level=nl)
        noise_success.append(s)
    
    # Plot
    fig, axes = plt.subplots(1, 3, figsize=(16, 5))
    fig.suptitle(f"Grover's Algorithm — n={n}, targets={targets}", fontsize=13)
    
    # Amplitude evolution
    axes[0].plot(probs_history, 'o-', color='#7c3aed', lw=2)
    axes[0].axvline(x=opt, color='#db2777', ls='--', label=f'Optimal ({opt})')
    axes[0].axhline(y=M/N, color='gray', ls=':', label=f'Initial M/N={M/N:.3f}')
    axes[0].set_xlabel('Iterations'); axes[0].set_ylabel('P(target)')
    axes[0].set_title('Amplitude Amplification'); axes[0].legend(); axes[0].grid(alpha=0.3)
    
    # Final distribution
    counts, _, _ = run_grover(n, targets, opt)
    heights = [counts.get(format(i,f'0{n}b'),0)/1000 for i in range(N)]
    colors = ['#fbbf24' if i in targets else '#4f46e5' for i in range(N)]
    axes[1].bar(range(N), heights, color=colors, edgecolor='white')
    axes[1].set_xlabel('State'); axes[1].set_ylabel('Probability')
    axes[1].set_title('Final Distribution (yellow=target)'); axes[1].grid(axis='y', alpha=0.3)
    
    # Noise sensitivity
    axes[2].plot([nl*100 for nl in noise_levels], [s*100 for s in noise_success],
                 'o-', color='#db2777', lw=2)
    axes[2].set_xlabel('Gate Error Rate (%)'); axes[2].set_ylabel('Success Rate (%)')
    axes[2].set_title('Noise Sensitivity'); axes[2].grid(alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('projects/grover_simulation/grover_analysis.png', dpi=100, bbox_inches='tight')
    plt.show()
    print("Saved: projects/grover_simulation/grover_analysis.png")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Grover's Algorithm Simulation")
    parser.add_argument('--n', type=int, default=3, help='Number of qubits')
    parser.add_argument('--targets', type=int, nargs='+', default=[5], help='Target indices')
    args = parser.parse_args()
    
    full_analysis(args.n, args.targets)
