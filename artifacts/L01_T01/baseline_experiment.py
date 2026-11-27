"""
Session 1 Baseline: Linear catalogue scan with correctness oracle.
Models: RAM operation counts, external-memory block transfers, work-span parallel estimate.
"""
from __future__ import annotations
import csv, json, math, random, time
from dataclasses import dataclass, asdict
from pathlib import Path

random.seed(42)
ROOT = Path(__file__).parent
FIXTURE = ROOT / "fixture_20_products.csv"

@dataclass
class Product:
    id: str
    title: str
    description: str
    category: str
    price_inr: int
    stock: int
    version: int

@dataclass
class ScanMetrics:
    n: int
    block_size: int
    processors: int
    matches: int
    comparisons: int
    field_accesses: int
    block_transfers: int
    ram_time_ms: float
    work: int
    span: int
    parallel_speedup_ideal: float

def load_csv(path: Path) -> list[Product]:
    rows = []
    with path.open() as f:
        for r in csv.DictReader(f):
            rows.append(Product(r['id'], r['title'], r['description'], r['category'],
                                int(r['price_inr']), int(r['stock']), int(r['version'])))
    return rows

def generate_catalogue(base: list[Product], n: int) -> list[Product]:
    if n <= len(base):
        return base[:n]
    cats = ['Laptops','Desktops','Tablets','Phones','Accessories','Monitors']
    rnd = random.Random(42)
    out = list(base)
    i = len(base) + 1
    while len(out) < n:
        cat = rnd.choice(cats)
        price = rnd.randint(15000, 150000)
        stock = rnd.choice([0,0,1,2,3,4,5,6,8,10,12,15,20])
        lightweight = rnd.choice(['Lightweight','Performance','Budget','Premium','Compact','Everyday'])
        purpose = rnd.choice(['programming','gaming','business','students','design','office work'])
        out.append(Product(
            id=f"P{i:04d}",
            title=f"{lightweight} {cat[:-1] if cat.endswith('s') else cat} {i}",
            description=f"{lightweight} {cat.lower()[:-1] if cat.endswith('s') else cat.lower()} for {purpose} with modern features",
            category=cat, price_inr=price, stock=stock, version=1
        ))
        i += 1
    return out

# Correctness oracle: independent, simple, readable reference implementation.
def oracle_filter(products: list[Product], category: str, max_price: int) -> list[str]:
    result = []
    for p in products:
        if p.category == category and p.stock > 0 and p.price_inr <= max_price:
            result.append(p.id)
    return result

# Baseline linear scan with explicit cost accounting.
def linear_scan(products: list[Product], category: str, max_price: int, block_size: int = 4, processors: int = 4):
    comparisons = 0
    field_accesses = 0
    matches = []
    # External-memory model: count block transfers when scanning contiguous records.
    block_transfers = math.ceil(len(products) / block_size) if products else 0

    t0 = time.perf_counter()
    for p in products:
        # Each predicate reads a field and performs a comparison.
        field_accesses += 1; comparisons += 1
        cat_ok = p.category == category
        field_accesses += 1; comparisons += 1
        stock_ok = p.stock > 0
        field_accesses += 1; comparisons += 1
        price_ok = p.price_inr <= max_price
        if cat_ok and stock_ok and price_ok:
            matches.append(p.id)
    t1 = time.perf_counter()

    # Work-span: work ~ total comparisons; span ~ comparisons per record * ceil(n/p) for naive parallel for + reduction overhead ignored.
    work = comparisons
    per_record = 3  # three predicate checks
    span = per_record * math.ceil(len(products) / max(1, processors)) + (math.ceil(math.log2(max(1,processors))) if processors > 1 else 0)
    speedup = work / span if span else 1.0
    return ScanMetrics(
        n=len(products), block_size=block_size, processors=processors,
        matches=len(matches), comparisons=comparisons, field_accesses=field_accesses,
        block_transfers=block_transfers, ram_time_ms=(t1-t0)*1000,
        work=work, span=span, parallel_speedup_ideal=round(speedup, 2)
    ), matches

def main():
    base = load_csv(FIXTURE)
    query = {"category":"Laptops","max_price_inr":60000}
    sizes = [20, 200, 1000]
    all_results = []
    for n in sizes:
        catalogue = generate_catalogue(base, n)
        metrics, ids = linear_scan(catalogue, query['category'], query['max_price_inr'], block_size=4, processors=4)
        expected = oracle_filter(catalogue, query['category'], query['max_price_inr'])
        ok = ids == expected
        rec = asdict(metrics)
        rec['correct'] = ok
        rec['expected_ids'] = expected
        rec['observed_ids'] = ids
        all_results.append(rec)
        print(f"n={n:4d} matches={metrics.matches:3d} comparisons={metrics.comparisons:5d} "
              f"blocks={metrics.block_transfers:4d} time_ms={metrics.ram_time_ms:.4f} correct={ok}")

    (ROOT / 'experiment_results.json').write_text(json.dumps({
        'query': query,
        'assumptions': {
            'ram': 'Each predicate evaluates one field access and one comparison; 3 predicates per record.',
            'external_memory': 'Catalogue stored contiguously; block size B=4 records; full scan transfers ceil(N/B) blocks.',
            'parallel_work_span': 'PRAM-style idealization: p=4 processors, work=comparisons, span=3*ceil(N/p)+ceil(log2(p)) reduction.',
            'cache_oblivious': 'Sequential scan has optimal asymptotic transfer Theta(N/B); no explicit cache parameter tuned.'
        },
        'results': all_results
    }, indent=2))
    print('Wrote experiment_results.json')

if __name__ == '__main__':
    main()
