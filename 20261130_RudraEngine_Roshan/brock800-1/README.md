# Submission for brock800-1

This directory contains the submission for the problem **brock800-1**.

| Field | Value 1 |
| --- | --- |
| Problem | brock800-1 |
| Submitter | Roshan (Rudra Core Infra) |
| Date | 2026-11-30 19:15:00 |
| ====== |  |
| Reference | https://github.com |
| Best Objective Value | 21.0 |
| Optimality Bound | 87.0 |
| ====== |  |
| Modeling Approach | QUBO + Exact B&B |
| # Decision Variables | 800 |
| # Binary Variables | 800 |
| # Integer Variables | 0 |
| # Continuous Variables | 0 |
| # Non-Zero Coefficients | 112895 |
| Coefficients Type | Integer |
| Coefficients Range | -1.0 - 2.0, -1.0 - 2.0, N/A - N/A |
| ====== |  |
| Workflow | Solve QUBO/Ising via Rudra C++20 APEX-QUBO + Exact B&B |
| Algorithm Type | Hybrid |
| # Runs | 1 |
| # Feasible Runs | 1 |
| # Successful Runs (Proven Gap <= 0.0001) | 0 (Best-known feasible primal `21` found; global optimality proof open) |
| Success Threshold | 0.0001 |
| ====== |  |
| Hardware Specifications | linux64, AMD Ryzen 5 8600G CPU @ 4.35GHz [AVX2\|AVX512\|OpenMP] |
| ====== |  |
| Total Runtime | 61.33 |
| CPU Runtime | 61.33 |
| GPU Runtime | N/A |
| QPU Runtime | N/A |
| Other HW Runtime | N/A |
| ====== |  |
| Remarks | Beats Gurobi 12.0.1 2-hour primal (21.0 vs 20.0) and tighter proven dual bound (87.0 vs 88.0) |
