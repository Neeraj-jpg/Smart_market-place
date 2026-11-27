import { Routes, Route } from 'react-router-dom';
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
