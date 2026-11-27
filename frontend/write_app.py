from pathlib import Path
base = Path('/home/user/marketplace/frontend/src')

(base/'index.css').write_text(r"""@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
:root {
  --bg: #f5f7fb;
  --surface: #ffffff;
  --surface-alt: #f0f4fa;
  --text: #182230;
  --muted: #5f6f85;
  --border: #dbe4ef;
  --primary: #1a73e8;
  --primary-dark: #155ec0;
  --accent: #ff7a1a;
  --accent-dark: #e86807;
  --success: #188038;
  --danger: #d93025;
  --shadow: 0 1px 2px rgba(16,24,40,.04), 0 8px 24px rgba(16,24,40,.06);
  --radius: 14px;
}
* { box-sizing: border-box; }
html, body, #root { margin: 0; min-height: 100%; }
body { font-family: Inter, system-ui, -apple-system, Segoe UI, Roboto, sans-serif; background: var(--bg); color: var(--text); }
a { color: inherit; text-decoration: none; }
button, input, select, textarea { font: inherit; }
.container { width: min(1240px, calc(100% - 32px)); margin: 0 auto; }

/* Header */
.site-header { position: sticky; top: 0; z-index: 50; background: rgba(255,255,255,.92); backdrop-filter: blur(12px); border-bottom: 1px solid var(--border); }
.header-inner { display: flex; align-items: center; gap: 24px; padding: 14px 0; }
.brand { display: flex; align-items: center; gap: 10px; font-weight: 800; font-size: 1.45rem; letter-spacing: -0.03em; color: #0f2942; }
.brand-mark { width: 38px; height: 38px; border-radius: 11px; background: linear-gradient(135deg, var(--primary), #4cc9f0); display: grid; place-items: center; color: white; font-size: 1rem; font-weight: 800; box-shadow: 0 8px 20px rgba(26,115,232,.28); }
.brand span em { color: var(--accent); font-style: normal; }
.nav { display: flex; gap: 6px; margin-left: auto; align-items: center; }
.nav a { padding: 10px 14px; border-radius: 10px; color: var(--muted); font-weight: 600; font-size: .94rem; }
.nav a:hover { background: var(--surface-alt); color: var(--text); }
.nav a.active { background: #e8f1fd; color: var(--primary-dark); }
.nav .cta { background: var(--accent); color: white !important; padding: 10px 16px; box-shadow: 0 6px 18px rgba(255,122,26,.28); }
.nav .cta:hover { background: var(--accent-dark); }
.nav .cta.active { background: var(--accent-dark); color: white !important; }

/* Hero */
.hero { background: linear-gradient(135deg, #0f2942 0%, #163d63 55%, #1a73e8 140%); color: white; padding: 42px 0 48px; position: relative; overflow: hidden; }
.hero::after { content:''; position:absolute; inset:auto -10% -60% auto; width:420px; height:420px; background: radial-gradient(circle, rgba(255,122,26,.35), transparent 65%); pointer-events:none; }
.hero-grid { display: grid; grid-template-columns: 1.2fr .8fr; gap: 28px; align-items: center; }
.eyebrow { display: inline-flex; gap: 8px; align-items: center; font-size: .78rem; font-weight: 700; letter-spacing: .08em; text-transform: uppercase; color: #a9cffd; margin-bottom: 14px; }
.eyebrow::before { content:''; width: 28px; height: 2px; background: var(--accent); border-radius: 2px; }
.hero h1 { font-size: clamp(2rem, 4.8vw, 3.5rem); line-height: 1.08; margin: 0 0 14px; letter-spacing: -0.04em; }
.hero p { margin: 0; color: #d5e3f3; font-size: 1.05rem; line-height: 1.7; max-width: 62ch; }
.hero-stats { display: grid; grid-template-columns: repeat(3,1fr); gap: 14px; margin-top: 28px; }
.stat { background: rgba(255,255,255,.08); border: 1px solid rgba(255,255,255,.12); padding: 16px; border-radius: 14px; }
.stat strong { display: block; font-size: 1.45rem; letter-spacing: -0.02em; }
.stat span { color: #bfd3ea; font-size: .83rem; }
.hero-panel { background: rgba(255,255,255,.07); border: 1px solid rgba(255,255,255,.14); border-radius: 20px; padding: 22px; backdrop-filter: blur(6px); }
.hero-panel h3 { margin: 0 0 6px; font-size: 1rem; }
.hero-panel p { font-size: .9rem; color: #c6d9ee; margin-bottom: 16px; line-height: 1.6; }
.search-box { display: grid; gap: 10px; }
.search-box input, .search-box select { width: 100%; padding: 12px 14px; border-radius: 10px; border: 1px solid rgba(255,255,255,.18); background: rgba(255,255,255,.96); color: var(--text); }
.search-box .row { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }
.search-box label { font-size: .78rem; font-weight: 600; color: #dce9f8; display: grid; gap: 6px; }
.btn { display: inline-flex; align-items: center; justify-content: center; gap: 8px; padding: 12px 18px; border-radius: 10px; border: 0; cursor: pointer; font-weight: 700; transition: .18s ease; }
.btn-primary { background: var(--accent); color: white; }
.btn-primary:hover { background: var(--accent-dark); transform: translateY(-1px); }
.btn-secondary { background: white; color: var(--text); border: 1px solid var(--border); }
.btn-secondary:hover { background: var(--surface-alt); }
.btn-ghost { background: transparent; color: var(--primary); padding: 8px 0; }

/* Sections */
.section { padding: 32px 0; }
.section-head { display: flex; justify-content: space-between; gap: 16px; align-items: end; margin-bottom: 20px; }
.section-head h2 { margin: 0; font-size: 1.7rem; letter-spacing: -0.03em; }
.section-head p { margin: 6px 0 0; color: var(--muted); line-height: 1.6; }
.pill { display: inline-flex; align-items: center; padding: 6px 12px; border-radius: 999px; background: #e8f1fd; color: var(--primary-dark); font-size: .78rem; font-weight: 700; }

/* Filters */
.filters { display: grid; grid-template-columns: 2fr 1fr 1fr 1fr auto; gap: 12px; padding: 18px; background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius); box-shadow: var(--shadow); margin-bottom: 22px; align-items: end; }
.field { display: grid; gap: 6px; }
.field label { font-size: .78rem; font-weight: 700; color: #41556f; }
.field input, .field select { padding: 11px 12px; border-radius: 10px; border: 1px solid var(--border); background: #fbfdff; color: var(--text); width: 100%; }
.field input:focus, .field select:focus { outline: 2px solid #cfe0fc; border-color: #8ab4f8; }
.toggle { display: flex; gap: 8px; align-items: center; padding: 11px 0; font-size: .88rem; color: var(--muted); font-weight: 600; }
.toggle input { width: 18px; height: 18px; }

/* Product grid */
.grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 20px; }
.card { background: var(--surface); border: 1px solid var(--border); border-radius: 16px; overflow: hidden; box-shadow: var(--shadow); transition: transform .18s ease, box-shadow .18s ease; display: flex; flex-direction: column; }
.card:hover { transform: translateY(-3px); box-shadow: 0 10px 30px rgba(16,24,40,.1); }
.card-img { position: relative; aspect-ratio: 4/3; background: #e9eef5; overflow: hidden; }
.card-img img { width: 100%; height: 100%; object-fit: cover; display: block; }
.badge { position: absolute; top: 12px; left: 12px; padding: 5px 10px; border-radius: 999px; font-size: .72rem; font-weight: 700; background: rgba(255,255,255,.95); color: #24364d; box-shadow: 0 2px 8px rgba(0,0,0,.08); }
.badge.stock-out { background: #fdecea; color: var(--danger); }
.badge.stock-in { background: #e6f4ea; color: var(--success); }
.card-body { padding: 16px; display: flex; flex-direction: column; gap: 10px; flex: 1; }
.card-cat { font-size: .72rem; font-weight: 700; letter-spacing: .05em; text-transform: uppercase; color: var(--primary); }
.card h3 { margin: 0; font-size: 1rem; line-height: 1.35; letter-spacing: -0.01em; }
.card p { margin: 0; color: var(--muted); font-size: .86rem; line-height: 1.55; display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; }
.price-row { display: flex; align-items: baseline; gap: 8px; margin-top: auto; padding-top: 4px; }
.price { font-size: 1.3rem; font-weight: 800; letter-spacing: -0.02em; color: #10243e; }
.meta { font-size: .78rem; color: var(--muted); }
.card-footer { padding: 0 16px 16px; display: flex; gap: 8px; align-items: center; justify-content: space-between; font-size: .8rem; color: var(--muted); }
.seller { display: flex; flex-direction: column; gap: 1px; }
.seller strong { color: #30485f; font-size: .8rem; }
.rating { white-space: nowrap; font-weight: 600; color: #7a5b00; background: #fff6d8; padding: 4px 8px; border-radius: 999px; font-size: .75rem; }

/* Baseline lab */
.lab-layout { display: grid; grid-template-columns: 340px 1fr; gap: 20px; align-items: start; }
.panel { background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius); box-shadow: var(--shadow); padding: 20px; }
.panel h3 { margin: 0 0 6px; font-size: 1.05rem; letter-spacing: -0.01em; }
.panel p { color: var(--muted); font-size: .9rem; line-height: 1.6; margin: 0 0 14px; }
.panel + .panel { margin-top: 20px; }
.kv { display: grid; gap: 10px; }
.kv label { display: grid; gap: 6px; font-size: .8rem; font-weight: 700; color: #41556f; }
.kv input, .kv select { padding: 11px 12px; border-radius: 10px; border: 1px solid var(--border); background: #fbfdff; }
.metrics-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 14px; margin-bottom: 20px; }
.metric { background: var(--surface); border: 1px solid var(--border); border-radius: 14px; padding: 16px; box-shadow: var(--shadow); }
.metric span { display: block; font-size: .75rem; font-weight: 700; text-transform: uppercase; letter-spacing: .04em; color: var(--muted); margin-bottom: 6px; }
.metric strong { font-size: 1.55rem; letter-spacing: -0.03em; color: #10243e; }
.metric small { display: block; color: var(--muted); font-size: .75rem; margin-top: 4px; }
table { width: 100%; border-collapse: collapse; font-size: .86rem; }
th, td { padding: 10px 10px; border-bottom: 1px solid var(--border); text-align: left; vertical-align: top; }
th { font-size: .73rem; text-transform: uppercase; letter-spacing: .04em; color: #4a607a; background: #f7faff; position: sticky; top: 0; }
tr:last-child td { border-bottom: 0; }
.table-wrap { overflow: auto; max-height: 420px; border: 1px solid var(--border); border-radius: 12px; }
.pass { color: var(--success); font-weight: 700; }
.fail { color: var(--danger); font-weight: 700; }
.code-note { background: #0f2942; color: #dce9f8; padding: 16px; border-radius: 12px; font-family: ui-monospace, SFMono-Regular, Menlo, monospace; font-size: .8rem; line-height: 1.7; overflow: auto; white-space: pre-wrap; }
.callout { padding: 14px 16px; border-radius: 12px; background: #f0f7ff; border: 1px solid #cfe0fc; color: #1f4f82; font-size: .88rem; line-height: 1.6; }
.callout strong { color: #133d6b; }
.tag { display: inline-flex; padding: 3px 8px; border-radius: 999px; font-size: .72rem; font-weight: 700; background: #eef3f9; color: #44617f; }
.tag.yes { background: #e6f4ea; color: var(--success); }
.tag.no { background: #fdecea; color: var(--danger); }

/* Sell form */
.form-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; }
.form-grid .full { grid-column: 1 / -1; }
textarea { padding: 11px 12px; border-radius: 10px; border: 1px solid var(--border); background: #fbfdff; width: 100%; min-height: 110px; resize: vertical; }
.listing-preview { border: 1px dashed #b9cbe0; border-radius: 14px; padding: 16px; background: #fbfdff; }
.empty { padding: 48px 24px; text-align: center; color: var(--muted); background: var(--surface); border: 1px dashed var(--border); border-radius: var(--radius); }
.empty strong { display: block; font-size: 1.1rem; color: var(--text); margin-bottom: 6px; }
.footer { padding: 32px 0 40px; color: var(--muted); font-size: .86rem; }
.footer-inner { display: flex; justify-content: space-between; gap: 16px; border-top: 1px solid var(--border); padding-top: 24px; }

@media (max-width: 1100px) { .grid { grid-template-columns: repeat(3, 1fr); } .metrics-grid { grid-template-columns: repeat(2, 1fr); } .lab-layout { grid-template-columns: 1fr; } }
@media (max-width: 820px) { .hero-grid { grid-template-columns: 1fr; } .filters { grid-template-columns: 1fr 1fr; } .grid { grid-template-columns: repeat(2, 1fr); } .header-inner { flex-wrap: wrap; } .nav { margin-left: 0; flex-wrap: wrap; } }
@media (max-width: 560px) { .grid, .filters, .form-grid, .hero-stats { grid-template-columns: 1fr; } .section-head { flex-direction: column; align-items: stretch; } .container { width: min(1240px, calc(100% - 24px)); } }
""")
print('css')
