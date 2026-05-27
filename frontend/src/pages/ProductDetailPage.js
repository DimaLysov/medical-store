import { useState, useEffect } from 'react';
import { useParams } from 'react-router-dom';
import { fetchProduct } from '../api/product';
import { addToCart } from '../api/cart';
import Toast from '../components/Toast';
import './styles/ProductDetailPage.css';

function ProductDetailPage() {
  const { productId } = useParams();
  const [product, setProduct] = useState(null);
  const [quantity, setQuantity] = useState(1);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [added, setAdded] = useState(false);

  useEffect(() => {
    fetchProduct(productId)
      .then((data) => setProduct(data))
      .catch((err) => setError(err.message))
      .finally(() => setLoading(false));
  }, [productId]);

  const handleAddToCart = async () => {
    if (product && quantity > 0) {
      await addToCart(product, quantity);
      setAdded(true);
      setTimeout(() => setAdded(false), 3000);
    }
  };

  if (loading) return <p>Загрузка...</p>;
  if (error) return <p className="error">{error}</p>;
  if (!product) return <p>Товар не найден</p>;

  const imageUrl = product.image ? `${process.env.REACT_APP_BASE_URL}${product.image}` : null;

  return (
    <div className="product-detail-page">
      <Toast message={added ? 'Товар добавлен в корзину' : null} />
      <div className="product-detail-content">
        {imageUrl && <img className="product-detail-image" src={imageUrl} alt={product.name} />}
        <div className="product-detail-info">
          <h2>{product.name}</h2>
          <p className="product-detail-price">{product.price} ₽</p>
          <p><strong>Категория:</strong> {product.category?.name}</p>
          <p><strong>Производитель:</strong> {product.manufacturer?.company_name} ({product.manufacturer?.country})</p>
          <p><strong>В наличии:</strong> {product.stock} шт.</p>
          <p><strong>Срок годности:</strong> {product.expiry_date}</p>
          <p><strong>Стерильность:</strong> {product.is_sterile ? 'Да' : 'Нет'}</p>
          {product.description && <p className="product-detail-desc">{product.description}</p>}

          <div className="product-detail-actions">
            <input
              type="number"
              min="1"
              max={product.stock}
              value={quantity}
              onChange={(e) => setQuantity(Math.max(1, parseInt(e.target.value) || 1))}
            />
            <button className="add-to-cart-btn" onClick={handleAddToCart}>
              Добавить в корзину
            </button>
          </div>
        </div>
      </div>
    </div>
  );
}

export default ProductDetailPage;
