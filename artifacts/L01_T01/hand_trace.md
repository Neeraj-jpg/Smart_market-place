# Session 1 — Hand Trace: Linear Catalogue Scan

## Query
Find all **in-stock laptops** with `price_inr <= 60000`.

**Predicates (evaluated per record, in order):**
1. `category == "Laptops"`
2. `stock > 0`
3. `price_inr <= 60000`

A record matches only if all three predicates are true.

## Manual Trace (20-record fixture)

| Step | ID  | Category | Stock | Price (INR) | C1 Cat? | C2 Stock? | C3 Price? | Match | Running Comparisons | Running Block Transfers (B=4) |
|------:|-----|----------|------:|------------:|:-------:|:---------:|:---------:|:-----:|--------------------:|------------------------------:|
| 1 | P01 | Laptops | 7  | 58990 | T | T | T | **YES** | 3 | 1 |
| 2 | P02 | Laptops | 4  | 79990 | T | T | F | no | 6 | 1 |
| 3 | P03 | Laptops | 12 | 34990 | T | T | T | **YES** | 9 | 1 |
| 4 | P04 | Laptops | 0  | 54990 | T | F | T | no | 12 | 1 |
| 5 | P05 | Laptops | 3  | 119990| T | T | F | no | 15 | 2 |
| 6 | P06 | Desktops| 9  | 45990 | F | T | T | no | 18 | 2 |
| 7 | P07 | Laptops | 5  | 59990 | T | T | T | **YES** | 21 | 2 |
| 8 | P08 | Laptops | 6  | 62990 | T | T | F | no | 24 | 2 |
| 9 | P09 | Laptops | 8  | 57990 | T | T | T | **YES** | 27 | 3 |
| 10| P10 | Laptops | 10 | 29990 | T | T | T | **YES** | 30 | 3 |
| 11| P11 | Laptops | 2  | 94990 | T | T | F | no | 33 | 3 |
| 12| P12 | Desktops| 15 | 28990 | F | T | T | no | 36 | 3 |
| 13| P13 | Laptops | 11 | 49990 | T | T | T | **YES** | 39 | 4 |
| 14| P14 | Desktops| 1  | 89990 | F | T | F | no | 42 | 4 |
| 15| P15 | Laptops | 0  | 41990 | T | F | T | no | 45 | 4 |
| 16| P16 | Laptops | 6  | 55990 | T | T | T | **YES** | 48 | 4 |
| 17| P17 | Tablets | 20 | 24990 | F | T | T | no | 51 | 5 |
| 18| P18 | Laptops | 4  | 52990 | T | T | T | **YES** | 54 | 5 |
| 19| P19 | Laptops | 3  | 88990 | T | T | F | no | 57 | 5 |
| 20| P20 | Laptops | 14 | 39990 | T | T | T | **YES** | 60 | 5 |

## Hand-trace Result
**Expected/Observed IDs:** `P01, P03, P07, P09, P10, P13, P16, P18, P20` (9 matches)

## Cost Summary (N=20, B=4, p=4)
- **RAM comparisons:** 3 × 20 = 60
- **Field accesses:** 3 × 20 = 60
- **External-memory block transfers:** ceil(20/4) = 5
- **Work-span:** Work = 60; Span = 3×ceil(20/4) + ceil(log2(4)) = 15 + 2 = 17; Ideal speedup = 60/17 ≈ 3.53×

All predicates are evaluated for every record in this baseline (no early exit, no index) so the cost model is transparent and comparable across later optimizations.
