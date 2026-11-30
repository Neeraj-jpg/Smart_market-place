import { NavLink } from 'react-router-dom';

export default function Header() {
  return (
    <header className="site-header">
      <div className="container header-inner">
        <NavLink to="/" className="brand" aria-label="Smart Marketplace Search and Real Time Analytics System home">
          <div className="brand-mark">M</div>
          <span>Smart Marketplace Search and Real Time Analytics System</span>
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
