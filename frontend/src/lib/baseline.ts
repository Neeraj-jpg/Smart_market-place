import type { Product } from '../data/catalogue';

export interface ScanMetrics {
  n: number;
  blockSize: number;
  processors: number;
  matches: number;
  comparisons: number;
  fieldAccesses: number;
  blockTransfers: number;
  ramTimeMs: number;
  work: number;
  span: number;
  parallelSpeedupIdeal: number;
  correct: boolean;
  expectedIds: string[];
  observedIds: string[];
}

export interface TraceStep {
  step: number;
  id: string;
  category: string;
  stock: number;
  priceInr: number;
  catOk: boolean;
  stockOk: boolean;
  priceOk: boolean;
  match: boolean;
  comparisons: number;
  blockTransfers: number;
}

export interface ScanQuery {
  category: string;
  maxPriceInr: number;
  inStockOnly: boolean;
}

export function oracleFilter(products: Product[], q: ScanQuery): string[] {
  const ids: string[] = [];
  for (const p of products) {
    const catOk = q.category === 'All' || p.category === q.category;
    const stockOk = !q.inStockOnly || p.stock > 0;
    const priceOk = p.priceInr <= q.maxPriceInr;
    if (catOk && stockOk && priceOk) ids.push(p.id);
  }
  return ids;
}

export function linearScan(products: Product[], q: ScanQuery, blockSize = 4, processors = 4): { metrics: ScanMetrics; ids: string[] } {
  let comparisons = 0;
  let fieldAccesses = 0;
  const ids: string[] = [];
  const blockTransfers = Math.ceil(products.length / blockSize);

  const t0 = performance.now();
  for (const p of products) {
    fieldAccesses++; comparisons++;
    const catOk = q.category === 'All' || p.category === q.category;
    fieldAccesses++; comparisons++;
    const stockOk = !q.inStockOnly || p.stock > 0;
    fieldAccesses++; comparisons++;
    const priceOk = p.priceInr <= q.maxPriceInr;
    if (catOk && stockOk && priceOk) ids.push(p.id);
  }
  const t1 = performance.now();

  const expected = oracleFilter(products, q);
  const correct = ids.length === expected.length && ids.every((v, i) => v === expected[i]);
  const work = comparisons;
  const perRecord = 3;
  const span = perRecord * Math.ceil(products.length / Math.max(1, processors)) + (processors > 1 ? Math.ceil(Math.log2(processors)) : 0);
  const speedup = span === 0 ? 1 : work / span;

  return {
    ids,
    metrics: {
      n: products.length, blockSize, processors,
      matches: ids.length, comparisons, fieldAccesses, blockTransfers,
      ramTimeMs: +(t1 - t0).toFixed(4),
      work, span, parallelSpeedupIdeal: +speedup.toFixed(2),
      correct, expectedIds: expected, observedIds: ids,
    },
  };
}

export function traceScan(products: Product[], q: ScanQuery, blockSize = 4): TraceStep[] {
  const steps: TraceStep[] = [];
  let comparisons = 0;
  for (let i = 0; i < products.length; i++) {
    const p = products[i];
    comparisons++; const catOk = q.category === 'All' || p.category === q.category;
    comparisons++; const stockOk = !q.inStockOnly || p.stock > 0;
    comparisons++; const priceOk = p.priceInr <= q.maxPriceInr;
    const match = catOk && stockOk && priceOk;
    steps.push({
      step: i + 1, id: p.id, category: p.category, stock: p.stock, priceInr: p.priceInr,
      catOk, stockOk, priceOk, match, comparisons,
      blockTransfers: Math.floor(i / blockSize) + 1,
    });
  }
  return steps;
}

export function runThreeSizeExperiment(generator: (n: number) => Product[], q: ScanQuery): ScanMetrics[] {
  return [20, 200, 1000].map((n) => linearScan(generator(n), q, 4, 4).metrics);
}
