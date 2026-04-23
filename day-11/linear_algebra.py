# day-11/linear_algebra.py
# Linear algebra concepts in quantum computing

import numpy as np

def demonstrate_inner_products():
    print("=== Inner Products ===\n")
    states = {
        '|0⟩': np.array([1, 0], dtype=complex),
        '|1⟩': np.array([0, 1], dtype=complex),
        '|+⟩': np.array([1, 1], dtype=complex) / np.sqrt(2),
        '|−⟩': np.array([1, -1], dtype=complex) / np.sqrt(2),
    }
    for na, a in states.items():
        for nb, b in states.items():
            ip = np.dot(a.conj(), b)
            if abs(ip) > 1e-10:
                print(f"  ⟨{na[1:-1]}|{nb[1:-1]}⟩ = {ip:.3f}")
    print("  (pairs not shown have inner product ≈ 0 — orthogonal)")

def demonstrate_unitarity():
    print("\n=== Unitary Gates (U†U = I) ===\n")
    gates = {
        'H': np.array([[1,1],[1,-1]], dtype=complex) / np.sqrt(2),
        'X': np.array([[0,1],[1,0]], dtype=complex),
        'Y': np.array([[0,-1j],[1j,0]], dtype=complex),
        'Z': np.array([[1,0],[0,-1]], dtype=complex),
        'S': np.array([[1,0],[0,1j]], dtype=complex),
    }
    for name, U in gates.items():
        ok = np.allclose(U.conj().T @ U, np.eye(2))
        print(f"  {name}: unitary={ok}, det={np.linalg.det(U):.3f}")

def demonstrate_eigenvalues():
    print("\n=== Eigenvalues ===\n")
    gates = {
        'X': np.array([[0,1],[1,0]], dtype=complex),
        'Z': np.array([[1,0],[0,-1]], dtype=complex),
        'H': np.array([[1,1],[1,-1]], dtype=complex) / np.sqrt(2),
    }
    for name, M in gates.items():
        vals, vecs = np.linalg.eig(M)
        print(f"{name}: eigenvalues={vals.round(3)}")
        for val, vec in zip(vals, vecs.T):
            print(f"  eigenstate={vec.round(3)}")

def demonstrate_density_matrix():
    print("\n=== Density Matrices ===\n")
    plus = np.array([1,1], dtype=complex) / np.sqrt(2)
    rho_pure = np.outer(plus, plus.conj())
    print(f"Pure |+⟩: Tr(ρ²)={np.trace(rho_pure@rho_pure).real:.3f} (=1 for pure)")
    
    k0 = np.array([1,0], dtype=complex)
    k1 = np.array([0,1], dtype=complex)
    rho_mixed = 0.5*np.outer(k0,k0.conj()) + 0.5*np.outer(k1,k1.conj())
    print(f"Mixed 50/50: Tr(ρ²)={np.trace(rho_mixed@rho_mixed).real:.3f} (<1 for mixed)")

def demonstrate_projection():
    print("\n=== Projection Operators ===\n")
    P0 = np.array([[1,0],[0,0]], dtype=complex)
    P1 = np.array([[0,0],[0,1]], dtype=complex)
    plus = np.array([1,1], dtype=complex) / np.sqrt(2)
    print(f"P(0) from |+⟩ = {np.linalg.norm(P0@plus)**2:.3f}")
    print(f"P(1) from |+⟩ = {np.linalg.norm(P1@plus)**2:.3f}")

if __name__ == "__main__":
    demonstrate_inner_products()
    demonstrate_unitarity()
    demonstrate_eigenvalues()
    demonstrate_density_matrix()
    demonstrate_projection()
