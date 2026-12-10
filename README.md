# Rudra Engine — Verified QOBLIB Benchmarks

Bit-exact 1-based solution files (`.sol`) and SHA-256 certificates produced by **Rudra Engine** (bare-metal C++20, OpenMP, AVX2/AVX-512) on an **AMD Ryzen 5 8600G** (zero GPUs, zero external solver dependencies).

## 1. ZIB QOBLIB — Maximum Independent Set (`07-independentset`)

- **C4000-5** (4,000 vars, 3,997,732 edges): **17** vs Gurobi 12.0.1's **12** (+41.7% better score, 12.2x tighter dual bound 329.0 vs 4,000.0, 45.16 s, 0 violations)
- **brock800-1** (800 vars, 112,095 edges): **21** vs Gurobi 12.0.1's **20** (238x faster than Gurobi's 2-hour run, 30.30 s, dual bound 87.0, 0 violations)

## 2. Independent Verification & SHA-256 Hashes (`SHA256SUMS.txt`)

```
ecf1a403d3be162ed9eff5f06ea94e2bae77cc12e59120432ebbbc0e800438eb  C4000-5.sol
c337d570898c0749666acd72afd462948a3ef9b73d474d34cd05c263a95bda65  brock800-1.sol
6b5c8ed3c0d7f43d9d97dc2cfa163138f1e00c3aa566bc4970ae2319ecef06f0  verify_sol.py
```

Verify against official ZIB `.gph` graphs or 0-indexed `.qubo` files:

```bash
python3 verify_sol.py C4000-5.gph C4000-5.sol
python3 verify_sol.py brock800-1.gph brock800-1.sol
```
