import os
import time
import csv
from math import comb
from itertools import combinations

def independent_sets_bruteforce(n):
    """
    Enumerate all independent sets of path P_n (vertices 1..n).
    Returns a dictionary: size -> count.
    """
    vertices = list(range(1, n+1))
    counts = {}
    # Iterate over all subsets (2^n possibilities)
    for mask in range(1 << n):
        subset = [vertices[i] for i in range(n) if (mask >> i) & 1]
        # Check independence: no two consecutive numbers
        is_independent = True
        for j in range(len(subset)-1):
            if subset[j+1] == subset[j] + 1:
                is_independent = False
                break
        if is_independent:
            k = len(subset)
            counts[k] = counts.get(k, 0) + 1
    return counts

def closed_form(n, k):
    """Closed form: C(n - k + 1, k), zero if k out of range."""
    if k < 0 or k > n - k + 1:
        return 0
    return comb(n - k + 1, k)

def verify_n_range(max_n=10):
    """
    Compare enumeration and closed form for n = 1 .. max_n.
    Returns list of rows for CSV: [n, k, enum_count, closed_count, match].
    """
    results = []
    for n in range(1, max_n+1):
        enum = independent_sets_bruteforce(n)
        for k in range(0, n+1):
            enum_val = enum.get(k, 0)
            closed_val = closed_form(n, k)
            match = (enum_val == closed_val)
            results.append([n, k, enum_val, closed_val, match])
    return results

def time_enumeration(n=20):
    """Time brute-force enumeration for given n."""
    start = time.perf_counter()
    independent_sets_bruteforce(n)
    elapsed = time.perf_counter() - start
    return elapsed

def time_formula(n=20):
    """Time closed-form evaluation for all k (fast)."""
    start = time.perf_counter()
    for k in range(0, n+1):
        closed_form(n, k)
    elapsed = time.perf_counter() - start
    return elapsed

def save_csv(data, filename="mwc_verification.csv"):
    """Save verification data to CSV in the target directory."""
    directory = r"D:\PYTHON\Project-MWC"
    os.makedirs(directory, exist_ok=True)
    filepath = os.path.join(directory, filename)
    with open(filepath, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(["n", "k", "Enumeration count", "Closed form", "Match"])
        writer.writerows(data)
    print(f"Saved verification data to {filepath}")

def print_small_table(max_n=8):
    """Print a table similar to Table 1 in the paper."""
    print("\nCounts for small n (k up to 6):")
    print("n\tq=0\tq=1\tq=2\tq=3\tq=4\tq=5\tq=6\tSum")
    for n in range(1, max_n+1):
        row = [str(n)]
        total = 0
        for k in range(0, 7):
            cnt = closed_form(n, k)
            row.append(str(cnt))
            total += cnt
        row.append(str(total))
        print("\t".join(row))

def main():
    # 1. Verify n = 1..10
    print("Verifying n = 1 to 10 ...")
    verification_data = verify_n_range(10)
    save_csv(verification_data)

    # 2. Print small table
    print_small_table(8)

    # 3. Timing for n = 20
    print("\nTiming for n = 20:")
    enum_time = time_enumeration(20)
    print(f"Brute-force enumeration (2^20 subsets): {enum_time:.4f} seconds")
    formula_time = time_formula(20)
    print(f"Closed-form evaluation (all k): {formula_time:.6f} seconds")

if __name__ == "__main__":
    main()