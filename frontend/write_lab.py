from pathlib import Path
base = Path('/home/user/marketplace/frontend/src')

(base/'pages/BaselineLab.tsx').write_text(r"""import { useMemo, useState } from 'react';
import { FIXTURE_20, generateCatalogue, type Category } from '../data/catalogue';
import { linearScan, runThreeSizeExperiment, traceScan } from '../lib/baseline';

const categories: Array<'All' | Category> = ['All','Laptops','Desktops','Tablets','Phones','Accessories','Monitors'];

function fmt(n: number) { return n.toLocaleString('en-IN'); }

export default function BaselineLab() {
  const [category, setCategory] = useState<'All' | Category>('Laptops');
  const [maxPrice, setMaxPrice] = useState(60000);
  const [inStockOnly, setInStockOnly] = useState(true);
  const [blockSize, setBlockSize] = useState(4);
  const [processors, setProcessors] = useState(4);

  const q = useMemo(() => ({ category, maxPriceInr: maxPrice, inStockOnly }), [category, maxPrice, inStockOnly]);
  const fixtureScan = useMemo(() => linearScan(FIXTURE_20, q, blockSize, processors), [q, blockSize, processors]);
  const trace = useMemo(() => traceScan(FIXTURE_20, q, blockSize), [q, blockSize]);
  const experiments = useMemo(() => runThreeSizeExperiment(generateCatalogue, q), [q]);

  return (
    <section className="section">
      <div className="container">
        <div className="section-head">
          <div>
            <div className="eyebrow" style={{color:'var(--primary)'}}>Session 1</div>
            <h2>Computational Baseline Lab</h2>
            <p>Linear catalogue scan baseline with correctness oracle, RAM/external-memory/work-span cost accounting, and reproducible three-size experiments.</p>
          </div>
          <div className="pill">Artifact: L01_T01</div>
        </div>

        <div className="lab-layout">
          <div>
            <div className="panel">
              <h3>Query & model parameters</h3>
              <p>Use the baseline scenario: in-stock laptops below INR 60,000. Change parameters to observe how costs scale.</p>
              <div className="kv">
                <label>Category
                  <select value={category} onChange={e => setCategory(e.target.value as 'All' | Category)}>
                    {categories.map(c => <option key={c} value={c}>{c}</option>)}
                  </select>
                </label>
                <label>Max price (INR)
                  <input type="number" min={0} step={1000} value={maxPrice} onChange={e => setMaxPrice(Number(e.target.value || 0))} />
                </label>
                <label className="toggle"><input type="checkbox" checked={inStockOnly} onChange={e => setInStockOnly(e.target.checked)} /> In-stock only</label>
                <label>Block size B (records/block)
                  <input type="number" min={1} value={blockSize} onChange={e => setBlockSize(Math.max(1, Number(e.target.value || 1)))} />
                </label>
                <label>Processors p (work-span)
                  <input type="number" min={1} value={processors} onChange={e => setProcessors(Math.max(1, Number(e.target.value || 1)))} />
                </label>
              </div>
            </div>

            <div className="panel">
              <h3>Cost model assumptions</h3>
              <div className="code-note">{`RAM model
- 3 predicate checks per record:
  category, stock, price.
- comparisons = 3N
- field_accesses = 3N

External-memory model
- Contiguous scan, block size B.
- block_transfers = ceil(N/B)

Work-span model (ideal PRAM)
- work = 3N
- span = 3*ceil(N/p) + ceil(log2(p))
- ideal_speedup = work/span

Cache-oblivious
- Sequential scan is asymptotically
  optimal at Theta(N/B) transfers;
  algorithm does not tune B.`}</div>
            </div>

            <div className="panel">
              <h3>Correctness oracle</h3>
              <p>The oracle is an independent reference filter with the same predicate semantics. A run passes only when observed IDs exactly match oracle IDs in order.</p>
              <div className={`callout`} style={{background: fixtureScan.metrics.correct ? '#e6f4ea' : '#fdecea', borderColor: fixtureScan.metrics.correct ? '#b7dfc5' : '#f3b8b2', color: fixtureScan.metrics.correct ? '#1f5f32' : '#8a1f17'}}>
                <strong>Fixture result:</strong> {fixtureScan.metrics.correct ? 'PASS' : 'FAIL'} — {fixtureScan.metrics.matches} matches, {fixtureScan.metrics.comparisons} comparisons.
              </div>
            </div>
          </div>

          <div>
            <div className="metrics-grid">
              <div className="metric"><span>Records scanned</span><strong>{fmt(fixtureScan.metrics.n)}</strong><small>20-record fixture</small></div>
              <div className="metric"><span>Comparisons</span><strong>{fmt(fixtureScan.metrics.comparisons)}</strong><small>RAM: 3 predicates/record</small></div>
              <div className="metric"><span>Block transfers</span><strong>{fmt(fixtureScan.metrics.blockTransfers)}</strong><small>B={blockSize} records/block</small></div>
              <div className="metric"><span>Ideal speedup</span><strong>{fixtureScan.metrics.parallelSpeedupIdeal}×</strong><small>p={processors}, work/span</small></div>
            </div>

            <div className="panel">
              <h3>Three-size experiment</h3>
              <p>Same query run at N=20, 200, 1000. Generated catalogues are deterministic (seeded) for reproducibility.</p>
              <div className="table-wrap" style={{maxHeight: 260}}>
                <table>
                  <thead><tr><th>N</th><th>Matches</th><th>Comparisons</th><th>Field accesses</th><th>Block transfers</th><th>RAM time (ms)</th><th>Work</th><th>Span</th><th>Speedup</th><th>Oracle</th></tr></thead>
                  <tbody>
                    {experiments.map(r => (
                      <tr key={r.n}>
                        <td>{fmt(r.n)}</td><td>{r.matches}</td><td>{fmt(r.comparisons)}</td><td>{fmt(r.fieldAccesses)}</td>
                        <td>{fmt(r.blockTransfers)}</td><td>{r.ramTimeMs.toFixed(4)}</td><td>{fmt(r.work)}</td><td>{fmt(r.span)}</td>
                        <td>{r.parallelSpeedupIdeal}×</td>
                        <td className={r.correct ? 'pass' : 'fail'}>{r.correct ? 'PASS' : 'FAIL'}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </div>

            <div className="panel" style={{marginTop: 20}}>
              <h3>Expected vs observed (N=20 fixture)</h3>
              <p>Exact ID comparison against the correctness oracle.</p>
              <div className="code-note" style={{marginBottom: 12}}>{`Expected: ${fixtureScan.metrics.expectedIds.join(', ') || '(none)'}
Observed: ${fixtureScan.metrics.observedIds.join(', ') || '(none)'}
Result:   ${fixtureScan.metrics.correct ? 'PASS — identical order and membership' : 'FAIL — mismatch detected'}`}</div>
              <div className="table-wrap">
                <table>
                  <thead><tr><th>Step</th><th>ID</th><th>Category</th><th>Stock</th><th>Price</th><th>Cat</th><th>Stock&gt;0</th><th>Price≤{fmt(maxPrice)}</th><th>Match</th><th>Comparisons</th><th>Blocks</th></tr></thead>
                  <tbody>
                    {trace.map(s => (
                      <tr key={s.id}>
                        <td>{s.step}</td><td><strong>{s.id}</strong></td><td>{s.category}</td><td>{s.stock}</td><td>₹{fmt(s.priceInr)}</td>
                        <td><span className={`tag ${s.catOk ? 'yes':'no'}`}>{s.catOk ? 'T':'F'}</span></td>
                        <td><span className={`tag ${s.stockOk ? 'yes':'no'}`}>{s.stockOk ? 'T':'F'}</span></td>
                        <td><span className={`tag ${s.priceOk ? 'yes':'no'}`}>{s.priceOk ? 'T':'F'}</span></td>
                        <td><span className={`tag ${s.match ? 'yes':'no'}`}>{s.match ? 'YES':'no'}</span></td>
                        <td>{s.comparisons}</td><td>{s.blockTransfers}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </div>

            <div className="panel" style={{marginTop: 20}}>
              <h3>Interpretation</h3>
              <p>
                The baseline linear scan is correct but scales linearly: comparisons grow as <strong>3N</strong> and block transfers as <strong>ceil(N/B)</strong>.
                Identical Big-O growth can still produce different run times because RAM counts primitive operations, external-memory counts block transfers,
                and work-span captures ideal parallelism. Real systems are further affected by cache behavior, branch prediction, memory layout, and I/O.
                This baseline and cost sheet become the reference for later indexing, layout, and parallel optimizations.
              </p>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}
""")
print('lab')
