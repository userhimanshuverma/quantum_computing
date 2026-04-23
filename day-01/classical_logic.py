# day-01/classical_logic.py
# Simulating classical logic gates in Python
# This is what classical computers do at their core

# ─── Basic Logic Gates ───────────────────────────────────────────────────────

def NOT(bit):
    """Flip a bit: 0 → 1, 1 → 0"""
    return 1 - bit

def AND(bit_a, bit_b):
    """Return 1 only if both inputs are 1"""
    return 1 if (bit_a == 1 and bit_b == 1) else 0

def OR(bit_a, bit_b):
    """Return 1 if at least one input is 1"""
    return 1 if (bit_a == 1 or bit_b == 1) else 0

def XOR(bit_a, bit_b):
    """Return 1 if inputs differ"""
    return 1 if bit_a != bit_b else 0

# ─── Demonstrate the Exponential Problem ─────────────────────────────────────

import itertools
import time

def brute_force_search(n_bits, target):
    """
    Search through all 2^n combinations of n bits to find a target.
    This demonstrates why classical search is slow for large inputs.
    """
    total_combinations = 2 ** n_bits
    print(f"\nSearching through {total_combinations:,} combinations of {n_bits} bits...")
    
    start = time.time()
    for i, combo in enumerate(itertools.product([0, 1], repeat=n_bits)):
        if combo == target:
            elapsed = time.time() - start
            print(f"Found target at position {i+1} of {total_combinations:,}")
            print(f"Time: {elapsed:.4f} seconds")
            return combo
    return None

# ─── Main Demo ────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("=== Classical Logic Gates ===")
    print(f"NOT(0) = {NOT(0)}")
    print(f"NOT(1) = {NOT(1)}")
    print(f"AND(1, 1) = {AND(1, 1)}")
    print(f"AND(1, 0) = {AND(1, 0)}")
    print(f"OR(0, 1) = {OR(0, 1)}")
    print(f"OR(0, 0) = {OR(0, 0)}")
    print(f"XOR(1, 0) = {XOR(1, 0)}")
    print(f"XOR(1, 1) = {XOR(1, 1)}")

    print("\n=== Exponential Search Demo ===")
    # Search for a specific 20-bit pattern
    # 2^20 = 1,048,576 combinations
    target = tuple([1, 0, 1, 1, 0, 0, 1, 0, 1, 1, 0, 1, 0, 0, 1, 1, 0, 1, 0, 1])
    brute_force_search(20, target)

    print("\n=== Why This Matters ===")
    for n in [10, 20, 30, 50, 100, 256]:
        combinations = 2 ** n
        print(f"  {n:3d} bits → {combinations:.2e} combinations")
    
    print("\nFor 256 bits (RSA key size), a classical computer would need")
    print("more time than the age of the universe to brute-force search.")
    print("Quantum algorithms can do this exponentially faster.")
