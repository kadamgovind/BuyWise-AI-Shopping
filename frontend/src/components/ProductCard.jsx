export default function ProductCard({ product }) {
  return (
    <div className="product-card">
      <img src={product.image} alt={product.name} />
      
      <h3>{product.name}</h3>
      
      <p className="price">₹{product.price}</p>
      
      <p className="rating">⭐ {product.rating}</p>
      
      <a href={product.link} target="_blank">
        <button>Buy Now</button>
      </a>
    </div>
  );
}