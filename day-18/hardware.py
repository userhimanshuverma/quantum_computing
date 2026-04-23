# day-18/hardware.py
# Simulating hardware characteristics

import numpy as np
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit_aer.noise import (NoiseModel, thermal_relaxation_error, ReadoutError)

def build_noise_model(t1, t2, gate_1q, gate_2q, readout_err):
    nm = NoiseModel()
    nm.add_all_qubit_quantum_error(thermal_relaxation_error(t1, t2, gate_1q), ['h','x','z'])
    err2 = thermal_relaxation_error(t1, t2, gate_2q).expand(
           thermal_relaxation_error(t1, t2, gate_2q))
    nm.add_all_qubit_quantum_error(err2, ['cx'])
    ro = ReadoutError([[1-readout_err, readout_err],[readout_err, 1-readout_err]])
    nm.add_all_qubit_readout_error(ro)
    return nm

def compare_platforms():
    print("=== Bell State Fidelity Across Platforms ===\n")
    qc = QuantumCircuit(2, 2)
    qc.h(0); qc.cx(0, 1); qc.measure_all()
    
    platforms = {
        'Ideal':           None,
        'Superconducting': build_noise_model(100e-6, 80e-6, 50e-9, 300e-9, 0.02),
        'Trapped Ion':     build_noise_model(1.0, 0.5, 10e-6, 200e-6, 0.005),
    }
    
    for name, nm in platforms.items():
        sim = AerSimulator(noise_model=nm) if nm else AerSimulator()
        counts = sim.run(qc, shots=1000).result().get_counts()
        correct = counts.get('00', 0) + counts.get('11', 0)
        print(f"{name}: {dict(sorted(counts.items()))}")
        print(f"  Bell fidelity: {correct/10:.1f}%\n")

def coherence_time_demo():
    print("=== Coherence Time vs Circuit Depth ===\n")
    t1, gate_time = 100e-6, 50e-9
    print(f"T1={t1*1e6:.0f}μs, gate={gate_time*1e9:.0f}ns → max gates ≈ {int(t1/gate_time)}\n")
    print(f"{'Depth':>8} {'Time (μs)':>12} {'Survival':>12}")
    for d in [1, 10, 100, 500, 1000, 2000]:
        t = d * gate_time
        print(f"{d:>8} {t*1e6:>12.3f} {np.exp(-t/t1):>12.4f}")

def hardware_summary():
    print("\n=== Platform Comparison ===\n")
    rows = [
        ("Superconducting", "IBM/Google/Rigetti", "~100μs", "~50ns", "~300ns", "~99.5%", "1000+", "15mK"),
        ("Trapped Ion",     "IonQ/Quantinuum",    "~min",   "~10μs", "~200μs","~99.9%", "~100",  "room"),
        ("Neutral Atom",    "QuEra/Pasqal",       "~sec",   "~1μs",  "~1ms",  "~99%",   "~1000", "room"),
    ]
    hdr = f"{'Platform':<18} {'Companies':<20} {'T1':<8} {'1q gate':<9} {'2q gate':<9} {'2q fid':<8} {'Qubits':<8} {'Temp'}"
    print(hdr); print("-"*len(hdr))
    for r in rows:
        print(f"{r[0]:<18} {r[1]:<20} {r[2]:<8} {r[3]:<9} {r[4]:<9} {r[5]:<8} {r[6]:<8} {r[7]}")

if __name__ == "__main__":
    compare_platforms()
    coherence_time_demo()
    hardware_summary()
