# Rudra Engine — Verified Optimization Benchmarks

Reproducible, independently verifiable solution files (`.sol`), verification scripts, and SHA-256 digests produced by **Rudra Engine** (zero-dependency bare-metal C++20, OpenMP, AVX2/AVX-512) on a single **AMD Ryzen 5 8600G** (6C/12T @ 4.35 GHz, zero GPUs, zero external solver dependencies).

---

## 1. ZIB QOBLIB — Maximum Independent Set (`07-independentset`)

Verified against official [ZIB-AOPT/QOBLIB](https://github.com/ZIB-AOPT/QOBLIB) DIMACS `.gph` graphs (`0` edge violations across all 5 instances).  
Official ZIB validation status: **[ZIB-AOPT/QOBLIB PR #113](https://github.com/ZIB-AOPT/QOBLIB/pull/113) (`All checks passed`)**.

| Instance | Vertices | Edges | Rudra Objective | QOBLIB Reference / BKV | Violations |
| :--- | :---: | :---: | :---: | :--- | :---: |
| `C4000-5` | 4,000 | 3,997,732 | **17** | 18 (Best Known) / 12 (Gurobi 12.0.1) | 0 |
| `brock800-1` | 800 | 112,095 | **21** | 21 (Best Known) / 20 (Gurobi 12.0.1) | 0 |
| `C500-9` | 500 | 12,418 | **57** | 57 (Matched Best Known) | 0 |
| `hamming10-4` | 1,024 | 89,600 | **40** | 40 (Matched Best Known) | 0 |
| `p_hat1500-3` | 1,500 | 277,006 | **94** | 94 (Matched Proven Optimal) | 0 |

---

## 2. ZIB QOBLIB — Low Autocorrelation Binary Sequences (`02-labs`)

Solved natively as a **4-body Spin HUBO** (eliminating 30,044 quadratic slack variables) using Rudra's hybrid Tensor SBM + Parallel Tempering / Memetic Tabu fusion core.

| Instance | Variables | 4-Body + 2-Body Terms | Rudra Energy | QOBLIB Status |
| :--- | :---: | :---: | :---: | :--- |
| `labs058` | 58 | 15,834 | **197** | **Matched Proven Global Optimum** |

---

## 3. Industrial MILP & Exact-Rational VIPR v1.1 Audit (`GPSX-LAB`)

Independently cross-checked against **SciPy HiGHS** (`scipy.optimize.milp`) using exact-rational `fractions.Fraction` arithmetic (`verify_vipr.py`) in **[GPSX-LAB/open-industrial-lp-benchmarks (`v2-milp`)](https://github.com/GPSX-LAB/open-industrial-lp-benchmarks/tree/main/v2-milp)**:

| Instance | HiGHS Opt | Rudra `.sol` Exact Obj | Max Row Residual | VIPR v1.1 Certificate |
| :--- | :---: | :---: | :---: | :--- |
| `05-cnc-bar-cutting-milp.mps` | $8845.0000 | $8845.0000 | `0.00e+0` | **Full MILP Certified** (`206 DER` steps, `0` errors) |
| `06-multiload-foundry-blend-milp.mps` | $12799.577278 | $12799.577278 | `3.02e-14` | **Full MILP Certified** (`501 DER` steps, `0` errors) |

---

## 4. MIPLIB 2017 — Maximum Independent Set (`sorrell` Family: 4/4 Sweep)

| Instance | Vertices | Edges | Rudra Primal (`-Obj`) | MIPLIB 2017 Reference | Time | Verification |
| :--- | :---: | :---: | :---: | :--- | :---: | :--- |
| `sorrell3` | 1,024 | 169,162 | **16** (`-16`) | 16 (Matched Proven Optimal) | **8.08s** | 0 violations (`sorrell3.sol`, `sorrell3_cert.json`) |
| `sorrell4` | 2,048 | 504,451 | **24** (`-24`) | 24 (Matched Proven Optimal, `hard`) | **15.97s** | 0 violations (`sorrell4.sol`, `sorrell4_cert.json`) |
| `sorrell7` | 2,048 | 39,424 | **198** (`-198`) | 198 (Matched Open BKV) | **120.24s** | 0 violations (`sorrell7.sol`, `sorrell7_cert.json`) |
| `sorrell8` | 2,046 | 18,944 | **350** (`-350`) | 350 (Matched Proven Optimal) | **5.17s** | 0 violations (`sorrell8.sol`, `sorrell8_cert.json`) |


## 5. Independent Verification & Checksums

Verify file integrity and solution correctness locally:

```bash
# 1. Verify SHA-256 checksums for all published artifacts
sha256sum -c SHA256SUMS.txt

# 2. Verify Maximum Independent Set solutions against official ZIB .gph graphs
python3 verify_sol.py C4000-5.gph C4000-5.sol
python3 verify_sol.py brock800-1.gph brock800-1.sol
python3 verify_sol.py C500-9.gph C500-9.sol
python3 verify_sol.py hamming10-4.gph hamming10-4.sol
python3 verify_sol.py p_hat1500-3.gph p_hat1500-3.sol

# 3. Verify LABS energy directly
python3 verify_labs.py labs058.sol
```

## Scope
- `07-independentset` and `02-labs` results are primal solutions verified for feasibility and objective value; dual optimality bounds are not claimed for those heuristic runs.
- `v2-milp` results are full branch-and-bound optimality proofs verified in exact-rational arithmetic via VIPR v1.1.
