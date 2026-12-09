# Submission for C4000-5

This directory contains the submission for the problem **C4000-5**.

| Field | Value 1 |
| --- | --- |
| Problem | C4000-5 |
| Submitter | Roshan (Rudra Core Infra) |
| Date | 2026-11-30 19:15:00 |
| ====== |  |
| Reference | https://github.com |
| Best Objective Value | 17.0 |
| Optimality Bound | 329.0 |
| ====== |  |
| Modeling Approach | QUBO + Exact B&B |
| # Decision Variables | 4000 |
| # Binary Variables | 4000 |
| # Integer Variables | 0 |
| # Continuous Variables | 0 |
| # Non-Zero Coefficients | 4001732 |
| Coefficients Type | Integer |
| Coefficients Range | -1.0 - 2.0, -1.0 - 2.0, N/A - N/A |
| ====== |  |
| Workflow | Solve Sparse CSR QUBO via Rudra C++20 APEX-QUBO + Exact Dual Bound |
| Algorithm Type | Hybrid |
| # Runs | 1 |
| # Feasible Runs | 1 |
| # Successful Runs  (Proven Gap <= 0.0001) | 0 (Best-Known Primal `17.0` Found; Global Optimality Proof Open) |
| Success Threshold | 0.0001 |
| ====== |  |
| Hardware Specifications | linux64, AMD Ryzen 5 8600G CPU @ 4.35GHz [AVX2\|AVX512\|OpenMP] |
| ====== |  |
| Total Runtime | 36.21 |
| CPU Runtime | 36.21 |
| GPU Runtime | N/A |
| QPU Runtime | N/A |
| Other HW Runtime | N/A |
| ====== |  |
| Remarks | Beats Gurobi 12.0.1 2-hour primal (17.0 vs 12.0) and 12.1x tighter proven dual bound (329.0 vs 4000.0) |
