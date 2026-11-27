from pathlib import Path
base = Path('/home/user/marketplace/frontend/src')

(base/'pages/SellProduct.tsx').write_text(r"""import { useState } from 'react';
import type { Category } from '../data/catalogue';

const categories: Category[] = ['Laptops','Desktops','Tablets','Phones','Accessories','Monitors'];

interface Draft {
  title: string; description: string; category: Category; priceInr: string; stock: string; location: string; seller: string; imageUrl: string; condition: 'New'|'Used'|'Refurbished';
}

const initial: Draft = { title:'', description:'', category:'Laptops', priceInr:'', stock:'1', location:'', seller:'', imageUrl:'', condition:'New' };

export default function SellProduct() {
  const [draft, setDraft] = useState<Draft>(initial);
  const [submitted, setSubmitted] = useState<Draft | null>(null);
  const onChange = (k: keyof Draft, v: string) => setDraft(d => ({ ...d, [k]: v }));
  const submit = (e: React.FormEvent) => {
    e.preventDefault();
    setSubmitted(draft);
  };

  return (
    <section className="section">
      <div className="container">
        <div className="section-head">
          <div>
            <div className="eyebrow" style={{color:'var(--primary)'}}>Seller workspace</div>
            <h2>List a product</h2>
            <p>Create a clear, trustworthy listing. In the full system, this submission is validated and persisted through the catalogue service.</p>
          </div>
        </div>

        <div className="lab-layout">
          <div className="panel">
            <h3>Product details</h3>
            <p>Fill in the information buyers need to make a confident decision.</p>
            <form onSubmit={submit} className="form-grid">
              <div className="field full"><label>Product title</label><input required value={draft.title} onChange={e=>onChange('title',e.target.value)} placeholder="e.g. SwiftBook Air 13" /></div>
              <div className="field full"><label>Description</label><textarea required value={draft.description} onChange={e=>onChange('description',e.target.value)} placeholder="Describe condition, specs, and key benefits" /></div>
              <div className="field"><label>Category</label><select value={draft.category} onChange={e=>onChange('category',e.target.value)}>{categories.map(c=><option key={c} value={c}>{c}</option>)}</select></div>
              <div className="field"><label>Condition</label><select value={draft.condition} onChange={e=>onChange('condition',e.target.value as Draft['condition'])}><option>New</option><option>Used</option><option>Refurbished</option></select></div>
              <div className="field"><label>Price (INR)</label><input required type="number" min={0} value={draft.priceInr} onChange={e=>onChange('priceInr',e.target.value)} /></div>
              <div className="field"><label>Stock quantity</label><input required type="number" min={0} value={draft.stock} onChange={e=>onChange('stock',e.target.value)} /></div>
              <div className="field"><label>Seller name</label><input required value={draft.seller} onChange={e=>onChange('seller',e.target.value)} placeholder="Your store or name" /></div>
              <div className="field"><label>Location</label><input required value={draft.location} onChange={e=>onChange('location',e.target.value)} placeholder="City" /></div>
              <div className="field full"><label>Image URL</label><input required value={draft.imageUrl} onChange={e=>onChange('imageUrl',e.target.value)} placeholder="https://..." /></div>
              <div className="full" style={{display:'flex', gap:12}}>
                <button className="btn btn-primary" type="submit">Publish listing</button>
                <button className="btn btn-secondary" type="button" onClick={()=>{setDraft(initial); setSubmitted(null);}}>Clear</button>
              </div>
            </form>
          </div>

          <div>
            <div className="panel">
              <h3>Listing preview</h3>
              <p>This is how your listing information will appear after validation.</p>
              {submitted ? (
                <div className="listing-preview">
                  <div className="pill" style={{marginBottom: 12}}>Listing ready for review</div>
                  <h3 style={{margin:'0 0 8px'}}>{submitted.title}</h3>
                  <p style={{margin:'0 0 12px', color:'var(--muted)'}}>{submitted.description}</p>
                  <table>
                    <tbody>
                      <tr><th>Category</th><td>{submitted.category}</td></tr>
                      <tr><th>Condition</th><td>{submitted.condition}</td></tr>
                      <tr><th>Price</th><td>₹{Number(submitted.priceInr||0).toLocaleString('en-IN')}</td></tr>
                      <tr><th>Stock</th><td>{submitted.stock}</td></tr>
                      <tr><th>Seller</th><td>{submitted.seller}</td></tr>
                      <tr><th>Location</th><td>{submitted.location}</td></tr>
                    </tbody>
                  </table>
                  {submitted.imageUrl && <img src={submitted.imageUrl} alt="Preview" style={{width:'100%', marginTop:14, borderRadius:12, maxHeight:260, objectFit:'cover'}} />}
                </div>
              ) : (
                <div className="empty"><strong>No listing submitted yet</strong>Complete the form to preview your product listing.</div>
              )}
            </div>
            <div className="panel">
              <h3>Quality checklist</h3>
              <div className="code-note">{`Before publishing:
- Use a clear, specific title
- Include honest condition details
- Set a realistic price
- Provide accurate stock count
- Use a high-quality image URL
- Verify category and location`}</div>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}
""")

(base/'App.tsx').write_text(r"""import { Routes, Route } from 'react-router-dom';
import Header from './components/Header';
import Marketplace from './pages/Marketplace';
import BaselineLab from './pages/BaselineLab';
import SellProduct from './pages/SellProduct';

export default function App() {
  return (
    <>
      <Header />
      <main>
        <Routes>
          <Route path="/" element={<Marketplace />} />
          <Route path="/baseline" element={<BaselineLab />} />
          <Route path="/sell" element={<SellProduct />} />
        </Routes>
      </main>
      <footer className="footer">
        <div className="container footer-inner">
          <div>© 2026 MarketFlow. A professional buy-and-sell marketplace prototype.</div>
          <div>Built with React, TypeScript, Spring Boot, and PostgreSQL.</div>
        </div>
      </footer>
    </>
  );
}
""")
print('remaining')
