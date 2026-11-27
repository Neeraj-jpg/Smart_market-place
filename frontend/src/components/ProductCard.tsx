import type { Product } from '../data/catalogue';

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
