# L01_T01 — Catalogue Ingestion and Baseline Evaluation

## 1. Input Fixture
- Fixture file: `fixture_20_products.csv`
- Records: 20 hand-traceable product records
- Query: `category=Laptops`, `inStockOnly=true`, `maxPriceInr=60000`

## 2. Code / Guided Trace
- Baseline implementation: `baseline_experiment.py`
- Guided hand trace: `hand_trace.md`
- Frontend interactive lab: `frontend/src/lib/baseline.ts` and `frontend/src/pages/BaselineLab.tsx`
- Backend API baseline: `backend/src/main/java/com/marketflow/service/BaselineScanService.java`

### Baseline algorithm
For each product in catalogue order, evaluate:
1. `category == "Laptops"`
2. `stock > 0`
3. `price_inr <= 60000`

If all predicates pass, append product ID to observed results. The correctness oracle applies the same predicates independently and the run passes only when observed IDs exactly match expected IDs.

## 3. Expected vs Observed Result

**Fixture (N=20)**
- Expected IDs: `P01, P03, P07, P09, P10, P13, P16, P18, P20`
- Observed IDs: `P01, P03, P07, P09, P10, P13, P16, P18, P20`
- Result: **PASS** (identical membership and order)

## 4. Reproducible Three-Size Experiment

| N | Matches | Comparisons | Field Accesses | Block Transfers (B=4) | RAM Time (ms) | Work | Span (p=4) | Ideal Speedup | Oracle |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|:---:|
| 20 | 9 | 60 | 60 | 5 | 0.0061 | 60 | 17 | 3.53× | PASS |
| 200 | 18 | 600 | 600 | 50 | 0.0351 | 600 | 152 | 3.95× | PASS |
| 1000 | 50 | 3000 | 3000 | 250 | 0.1287 | 3000 | 752 | 3.99× | PASS |

Source: `experiment_results.json`, generated with seeded catalogue generation (`seed=42`).

## 5. Cost Model Sheet

See `cost_model_sheet.csv`.

Assumptions:
- **RAM:** 3 comparisons and 3 field accesses per record; no early exit for transparent baseline accounting.
- **External memory:** contiguous layout, block size `B=4` records, full scan transfers `ceil(N/B)` blocks.
- **Work-span:** ideal PRAM, `p=4`, work = `3N`, span = `3*ceil(N/p)+ceil(log2(p))`.
- **Cache-oblivious:** sequential scan achieves asymptotically optimal `Theta(N/B)` transfers without tuning `B`.

## 6. Individual Explanation

The linear scan baseline is correct because it checks every catalogue record against the same explicit predicates used by the independent oracle. For the 20-record fixture, both the hand trace and the program produce the same nine IDs, confirming correctness.

The experiment shows why identical Big-O growth can still lead to different real-world performance. In the RAM model, cost grows as `3N` comparisons, so doubling or scaling data increases primitive operations linearly. In the external-memory model, the same scan costs `ceil(N/B)` block transfers; performance depends on how records are laid out and transferred, not just how many comparisons are made. In the work-span model, total work remains `3N`, but ideal parallel span shrinks roughly by `p`, giving an upper-bound speedup near 4 for large `N` with `p=4`. A cache-oblivious sequential scan is asymptotically efficient in block transfers without knowing cache parameters, but actual runtime still depends on hardware, memory hierarchy, and implementation overhead.

This baseline establishes the correctness oracle and cost reference used by later optimizations: indexing for exact queries, compact summaries, vector retrieval, streaming analytics, and distributed experiments must all be evaluated against this measured baseline.
