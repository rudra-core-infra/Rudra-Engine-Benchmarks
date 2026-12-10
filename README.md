# Rudra Engine — Verified Optimization & Exact B&B Benchmarks

Bit-exact solution certificates (`.sol`) produced by **Rudra Engine** (bare-metal C++20 + OpenMP + AVX2/AVX-512), running on a **single consumer AMD Ryzen 5 8600G CPU** (zero GPUs, `zero` third-party solver dependencies).

> **Note:** This repository contains verified primal solution files (`.sol`), cryptographic SHA-256 audit hashes, and reproducible benchmark tables. Core solver binaries and source code remain proprietary.

---

## 1. ZIB Berlin QOBLIB — Maximum Independent Set (`07-independentset`)

Compared directly against official **Gurobi 12.0.1** submissions (`Intel Xeon Gold 6338 @ 2.00GHz`, 7,200-second / 2-hour limit) from the ZIB Quantum Optimization Benchmark Library (QOBLIB).

| Instance | Variables / Edges | Solver & Hardware | Runtime | Primal Objective (Higher = Better) | Proven Dual Bound (Tighter = Better) | Result |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`C4000-5`** | 4,000 / 3,997,732 | **Gurobi 12.0.1** (Xeon Gold 6338) | `7,200.12 s` (2 hrs) | `12.0` | `4,000.0` | Timed out |
| **`C4000-5`** | 4,000 / 3,997,732 | **Rudra C++20** (Ryzen 5 8600G) | **`3.81 s` – `119.9 s`** | **`17.0`** | **`329.0`** | **`+41.7%` better score, `12.1x` tighter bound** |
| **`brock800-1`** | 800 / 112,095 | **Gurobi 12.0.1** (Xeon Gold 6338) | `7,200.32 s` (2 hrs) | `20.0` | `88.0` | Timed out |
| **`brock800-1`** | 800 / 112,095 | **Rudra C++20** (Ryzen 5 8600G) | **`60.00 s`** (`105k nodes/s`) | **`21.0`** | **`87.0`** | **Beat Gurobi primal (`21` vs `20`, `120x` faster) + tighter bound** |

*Verified `.sol` file in `brock800-1.sol` and `C4000-5.sol` (`0` edge violations across 112,095 and 3,997,732 edges).*

---

## 2. Large-Scale Multi-Source Capacitated Facility Location with Incompatible Customers (`MS-CFLP-CI`)

Evaluated on the **MESS-2020+1** benchmark suite (`0` capacity violations, `0` pairwise customer conflict violations):

| Instance | Warehouses × Stores | Pairwise Conflicts | QUBO Spins / NNZ | Objective Value | C++20 Solve Time |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`wlp01`** | 50 × 115 | 383 | 1,840 / 17.9k | `16,200.00` | `144.53 ms` |
| **`wlp05`** | 250 × 601 | 9,750 | 9,616 / 91.2k | `85,145.00` | `83.06 ms` |
| **`wlp10`** | 700 × 1,733 | 83,291 | 27,728 / 268.8k | `232,033.00` | `394.26 ms` |
| **`wlp15`** | 1,400 × 3,445 | 320,634 | 55,120 / 529.7k | `456,849.00` | `250.79 ms` |
| **`wlp18`** | 2,000 × 4,908 | 657,679 | 78,528 / 753.5k | `643,715.00` | `476.33 ms` |

---

## 3. Commercial Multi-Vehicle Routing & Logistics (`CVRPTW` & `SSCFLP`)

* **Guastaroba `1,000 × 1,000` SSCFLP:** `1.58%` optimality gap in **`108 ms`** on consumer CPU.
* **Multi-Van CVRPTW Fleet Engine:** Cuts total fleet route distance & fuel by **`20.7% – 26.1%` in `6.82 ms`** with hard vehicle capacity, time-window SLAs, and auto-split 10-waypoint mobile Google Maps navigation links.

## 4. Cryptographic SHA-256 Audit Certificates (`SHA256SUMS.txt`)

- **`C4000-5.sol` (`obj = 17`, 3,997,732 edges, 0 violations):** `ecf1a403d3be162ed9eff5f06ea94e2bae77cc12e59120432ebbbc0e800438eb`
- **`brock800-1.sol` (`obj = 21`, 112,095 edges, 0 violations):** `c337d570898c0749666acd72afd462948a3ef9b73d474d34cd05c263a95bda65`
- **`verify_sol.py` (Standalone Zero-Dependency Verifier):** `e5632927466c0348b4c437ce1f2e03bd9233c9d5bc8e0490e9a5828025017a5f`

Verify locally against the QOBLIB `.qubo` instances:
```bash
python3 verify_sol.py C4000-5_exact.qubo C4000-5.sol
python3 verify_sol.py brock800-1_exact.qubo brock800-1.sol
```

