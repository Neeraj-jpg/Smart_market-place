from pathlib import Path
base = Path('/home/user/marketplace/frontend/src')

(base/'components/Header.tsx').write_text(r"""import { NavLink } from 'react-router-dom';

export default function Header() {
  return (
    <header className="site-header">
      <div className="container header-inner">
        <NavLink to="/" className="brand" aria-label="MarketFlow home">
          <div className="brand-mark">M</div>
          <span>Market<em>Flow</em></span>
        </NavLink>
        <nav className="nav">
          <NavLink to="/" end className={({isActive}) => isActive ? 'active' : ''}>Explore</NavLink>
          <NavLink to="/baseline" className={({isActive}) => isActive ? 'active' : ''}>Baseline Lab</NavLink>
          <NavLink to="/sell" className={({isActive}) => `cta ${isActive ? 'active' : ''}`}>Sell an Item</NavLink>
        </nav>
      </div>
    </header>
  );
}
""")

(base/'components/ProductCard.tsx').write_text(r"""import type { Product } from '../data/catalogue';

function formatInr(value: number) {
  return new Intl.NumberFormat('en-IN', { style: 'currency', currency: 'INR', maximumFractionDigits: 0 }).format(value);
}

export default function ProductCard({ product }: { product: Product }) {
  const inStock = product.stock > 0;
  return (
    <article className="card">
      <div className="card-img">
        <img src={product.imageUrl} alt={product.title} loading="lazy" />
        <span className={`badge ${inStock ? 'stock-in' : 'stock-out'}`}>{inStock ? `${product.stock} in stock` : 'Out of stock'}</span>
      </div>
      <div className="card-body">
        <div className="card-cat">{product.category}</div>
        <h3>{product.title}</h3>
        <p>{product.description}</p>
        <div className="price-row">
          <div className="price">{formatInr(product.priceInr)}</div>
          <div className="meta">{product.condition}</div>
        </div>
      </div>
      <div className="card-footer">
        <div className="seller">
          <strong>{product.seller}</strong>
          <span>{product.location}</span>
        </div>
        <div className="rating">★ {product.rating} ({product.reviews})</div>
      </div>
    </article>
  );
}
""")

(base/'pages/Marketplace.tsx').write_text(r"""import { useMemo, useState } from 'react';
import ProductCard from '../components/ProductCard';
import { DEFAULT_CATALOGUE, type Category } from '../data/catalogue';
import { linearScan } from '../lib/baseline';

const categories: Array<'All' | Category> = ['All', 'Laptops', 'Desktops', 'Tablets', 'Phones', 'Accessories', 'Monitors'];

export default function Marketplace() {
  const [text, setText] = useState('lightweight laptop for programming');
  const [category, setCategory] = useState<'All' | Category>('Laptops');
  const [maxPrice, setMaxPrice] = useState(60000);
  const [inStockOnly, setInStockOnly] = useState(true);

  const result = useMemo(() => {
    const q = { category, maxPriceInr: maxPrice, inStockOnly };
    const scanned = linearScan(DEFAULT_CATALOGUE, q, 4, 4);
    const lower = text.trim().toLowerCase();
    const filteredIds = new Set(scanned.ids);
    const items = DEFAULT_CATALOGUE.filter(p => filteredIds.has(p.id)).filter(p => {
      if (!lower) return true;
      const hay = `${p.title} ${p.description} ${p.category}`.toLowerCase();
      return lower.split(/\s+/).filter(Boolean).every(tok => hay.includes(tok));
    });
    return { items, metrics: scanned.metrics };
  }, [text, category, maxPrice, inStockOnly]);

  return (
    <>
      <section className="hero">
        <div className="container hero-grid">
          <div>
            <div className="eyebrow">Smart Marketplace Prototype</div>
            <h1>Buy and sell products with confidence.</h1>
            <p>
              MarketFlow brings marketplace discovery, seller listings, and transparent baseline search evaluation into one professional experience.
              Start with the exact catalogue scan baseline, then evolve toward richer search and analytics capabilities.
            </p>
            <div className="hero-stats">
              <div className="stat"><strong>{DEFAULT_CATALOGUE.length.toLocaleString()}</strong><span>Catalogue products</span></div>
              <div className="stat"><strong>{result.metrics.matches}</strong><span>Exact filter matches</span></div>
              <div className="stat"><strong>{result.metrics.comparisons.toLocaleString()}</strong><span>Baseline comparisons</span></div>
            </div>
          </div>
          <div className="hero-panel">
            <h3>Quick search</h3>
            <p>Try the Session 1 scenario: find in-stock laptops under INR 60,000 for programming.</p>
            <div className="search-box">
              <label>Search intent
                <input value={text} onChange={e => setText(e.target.value)} placeholder="e.g. lightweight laptop for programming" />
              </label>
              <div className="row">
                <label>Category
                  <select value={category} onChange={e => setCategory(e.target.value as 'All' | Category)}>
                    {categories.map(c => <option key={c} value={c}>{c}</option>)}
                  </select>
                </label>
                <label>Max price (INR)
                  <input type="number" value={maxPrice} min={0} step={1000} onChange={e => setMaxPrice(Number(e.target.value || 0))} />
                </label>
              </div>
              <label className="toggle" style={{color:'#dce9f8'}}>
                <input type="checkbox" checked={inStockOnly} onChange={e => setInStockOnly(e.target.checked)} />
                In-stock items only
              </label>
            </div>
          </div>
        </div>
      </section>

      <section className="section">
        <div className="container">
          <div className="section-head">
            <div>
              <h2>Explore products</h2>
              <p>Exact baseline filter uses a linear scan over the catalogue. Keyword intent is applied after exact filters for this prototype view.</p>
            </div>
            <div className="pill">{result.items.length} visible results</div>
          </div>

          <div className="filters">
            <div className="field">
              <label>Keyword intent</label>
              <input value={text} onChange={e => setText(e.target.value)} placeholder="Search by title or description" />
            </div>
            <div className="field">
              <label>Category</label>
              <select value={category} onChange={e => setCategory(e.target.value as 'All' | Category)}>
                {categories.map(c => <option key={c} value={c}>{c}</option>)}
              </select>
            </div>
            <div className="field">
              <label>Max price (INR)</label>
              <input type="number" value={maxPrice} min={0} step={1000} onChange={e => setMaxPrice(Number(e.target.value || 0))} />
            </div>
            <div className="field">
              <label>Availability</label>
              <label className="toggle"><input type="checkbox" checked={inStockOnly} onChange={e => setInStockOnly(e.target.checked)} /> In stock only</label>
            </div>
            <button className="btn btn-secondary" onClick={() => { setText(''); setCategory('All'); setMaxPrice(200000); setInStockOnly(false); }}>Reset</button>
          </div>

          <div className="callout" style={{marginBottom: 20}}>
            <strong>Baseline scan:</strong> scanned {result.metrics.n.toLocaleString()} products, evaluated {result.metrics.comparisons.toLocaleString()} comparisons,
            simulated {result.metrics.blockTransfers.toLocaleString()} block transfers (B={result.metrics.blockSize}), and returned {result.metrics.matches} exact matches.
            Correctness oracle: <span className={result.metrics.correct ? 'pass' : 'fail'}>{result.metrics.correct ? 'PASS' : 'FAIL'}</span>.
          </div>

          {result.items.length === 0 ? (
            <div className="empty"><strong>No products match your filters</strong>Try widening the price limit, changing category, or clearing keyword intent.</div>
          ) : (
            <div className="grid">
              {result.items.map(p => <ProductCard key={p.id} product={p} />)}
            </div>
          )}
        </div>
      </section>
    </>
  );
}
""")
print('ok')
