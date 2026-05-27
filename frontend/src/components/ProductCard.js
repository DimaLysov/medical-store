import { useNavigate } from 'react-router-dom';
import './styles/ProductCard.css';

function ProductCard({ product }) {
  const navigate = useNavigate();
  const imageUrl = product.image ? `${process.env.REACT_APP_BASE_URL}${product.image}` : null;

  return (
    <div className="product-card" onClick={() => navigate(`/product/${product.id}`)}>
      {imageUrl && <img className="product-card-image" src={imageUrl} alt={product.name} />}
      <div className="product-card-info">
        <h3 className="product-card-name">{product.name}</h3>
        <p className="product-card-price">{product.price} ₽</p>
        {product.is_sterile && <span className="product-card-sterile">Стерильный</span>}
      </div>
    </div>
  );
}

export default ProductCard;
