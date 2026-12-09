#!/usr/bin/env python3
"""
Standalone Zero-Dependency Verifier for Rudra Engine .sol Certificates
Usage: python3 verify_sol.py <instance.qubo> <solution.sol>
"""
import sys

def verify(qubo_path, sol_path):
    x = {}
    claimed_obj = None
    with open(sol_path) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if line.startswith("=obj="):
                claimed_obj = float(line.split()[1])
            else:
                parts = line.split()
                var_idx = int(parts[0].replace("x_", "")) - 1
                x[var_idx] = int(round(float(parts[1])))

    violations = 0
    edges_checked = 0
    with open(qubo_path) as f:
        header = f.readline().split()
        n_vars = int(header[0])
        for line in f:
            parts = line.split()
            if len(parts) < 3:
                continue
            u, v, w = int(parts[0]), int(parts[1]), float(parts[2])
            if u != v and w > 0:
                edges_checked += 1
                if x.get(u, 0) == 1 and x.get(v, 0) == 1:
                    violations += 1

    ones = sum(1 for v in x.values() if v == 1)
    print(f"File           : {sol_path}")
    print(f"Claimed Obj    : {claimed_obj}")
    print(f"Verified Ones  : {ones}")
    print(f"Edges Checked  : {edges_checked}")
    print(f"Edge Violations: {violations}")
    assert violations == 0, f"FAILED: {violations} edge violations found!"
    if claimed_obj is not None:
        assert int(claimed_obj) == ones, f"FAILED: claimed {claimed_obj} != {ones}"
    print("STATUS         : VERIFIED OK (0 VIOLATIONS)")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python3 verify_sol.py <instance.qubo> <solution.sol>")
        sys.exit(1)
    verify(sys.argv[1], sys.argv[2])
