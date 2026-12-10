#!/usr/bin/env python3
"""
Standalone Zero-Dependency Verifier for Rudra Engine .sol Files.
Supports ZIB QOBLIB 1-based node index lists (# Objective value = K) as well as x_i / x#i 0-1 vectors.
"""
import sys

def parse_sol(sol_path):
    claimed_obj = None
    nodes = []
    with open(sol_path) as f:
        for raw in f:
            line = raw.strip()
            if not line:
                continue
            if line.startswith("# Objective value ="):
                claimed_obj = float(line.split("=")[1].strip())
                continue
            if line.startswith("=obj="):
                claimed_obj = float(line.split()[1].strip())
                continue
            if line.startswith("#"):
                continue
            parts = line.split()
            if len(parts) == 1:
                idx = int(parts[0])
                assert idx >= 1, f"Invalid 1-based node index: {idx}"
                nodes.append(idx)
            else:
                idx = int(parts[0].replace("x_", "").replace("x#", ""))
                val = float(parts[1])
                if val not in (0.0, 1.0):
                    raise ValueError(f"Non-binary value at {parts[0]}: {val}")
                if int(val) == 1:
                    nodes.append(idx)
    assert len(nodes) == len(set(nodes)), "Duplicate nodes detected!"
    return claimed_obj, sorted(nodes)

def verify_qubo(qubo_path, sol_path):
    claimed_obj, nodes = parse_sol(sol_path)
    node_set = set(nodes)
    violations = 0
    edges = 0
    with open(qubo_path) as f:
        f.readline()
        for raw in f:
            p = raw.split()
            if len(p) < 3:
                continue
            u, v, w = int(p[0]) + 1, int(p[1]) + 1, float(p[2])
            if u != v and w > 0:
                edges += 1
                if u in node_set and v in node_set:
                    violations += 1
    print(f"File            : {sol_path}")
    print(f"Claimed Obj     : {claimed_obj}")
    print(f"Verified Nodes  : {len(nodes)}")
    print(f"Edges Checked   : {edges}")
    print(f"Edge Violations : {violations}")
    assert violations == 0, f"FAILED: {violations} edge violations!"
    if claimed_obj is not None:
        assert abs(claimed_obj - len(nodes)) < 1e-9, f"Mismatch: {claimed_obj} != {len(nodes)}"
    print("VERDICT         : PASS (0 VIOLATIONS)\n")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python3 verify_sol.py <instance_0indexed.qubo> <solution.sol>")
        sys.exit(1)
    verify_qubo(sys.argv[1], sys.argv[2])
