from pathlib import Path
base = Path('/home/user/marketplace/frontend')

(base/'index.html').write_text(r"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Marketplace | Buy & Sell Smarter</title>
    <meta name="description" content="A modern marketplace to buy and sell products with smart search, transparent pricing, and trusted sellers." />
  </head>
  <body>
    <div id="root"></div>
    <script type="module" src="/src/main.tsx"></script>
  </body>
</html>
""")

(base/'src/main.tsx').write_text(r"""import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import { BrowserRouter } from 'react-router-dom'
import './index.css'
import App from './App'

createRoot(document.getElementById('root')!).render(
  <StrictMode>
    <BrowserRouter>
      <App />
    </BrowserRouter>
  </StrictMode>,
)
""")
print('ok')
