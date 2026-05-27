import { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { getCart, updateCartItem, removeFromCart } from '../api/cart';
import { createOrder } from '../api/order';
import CartItem from '../components/CartItem';
import './styles/CartPage.css';

function CartPage() {
  const navigate = useNavigate();
  const [cart, setCart] = useState([]);
  const [loading, setLoading] = useState(true);
  const [client, setClient] = useState({ full_name: '', phone: '', email: '', delivery_address: '' });
  const [success, setSuccess] = useState(false);
  const [error, setError] = useState(null);

  const refreshCart = async () => {
    const data = await getCart();
    setCart(data);
    setLoading(false);
  };

  useEffect(() => { refreshCart(); }, []);

  const handleUpdate = async (cartItemId, quantity) => {
    await updateCartItem(cartItemId, quantity);
    await refreshCart();
  };

  const handleRemove = async (cartItemId) => {
    await removeFromCart(cartItemId);
    await refreshCart();
  };

  const total = cart.reduce((sum, item) => sum + item.price * item.quantity, 0);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError(null);
    try {
      await createOrder(client);
      setCart([]);
      setSuccess(true);
    } catch (err) {
      setError(err.message);
    }
  };

  if (loading) return <div className="cart-page"><p>Загрузка...</p></div>;

  if (success) {
    return (
      <div className="cart-page">
        <h2>Заказ оформлен!</h2>
        <p>Спасибо за покупку. Ваш заказ принят в обработку.</p>
        <button className="checkout-btn" onClick={() => navigate('/orders')}>
          Посмотреть мои заказы
        </button>
      </div>
    );
  }

  return (
    <div className="cart-page">
      <h2>Корзина</h2>
      {cart.length === 0 ? (
        <p>Корзина пуста</p>
      ) : (
        <>
          <div className="cart-items">
            {cart.map((item) => (
              <CartItem
                key={item.id}
                item={item}
                onUpdate={handleUpdate}
                onRemove={handleRemove}
              />
            ))}
          </div>
          <p className="cart-total">Итого: {total.toFixed(2)} ₽</p>

          <h3>Оформление заказа</h3>
          {error && <p className="error">{error}</p>}
          <form className="checkout-form" onSubmit={handleSubmit}>
            <input
              type="text"
              placeholder="ФИО"
              required
              value={client.full_name}
              onChange={(e) => setClient({ ...client, full_name: e.target.value })}
            />
            <input
              type="tel"
              placeholder="Телефон"
              required
              value={client.phone}
              onChange={(e) => setClient({ ...client, phone: e.target.value })}
            />
            <input
              type="email"
              placeholder="Email"
              required
              value={client.email}
              onChange={(e) => setClient({ ...client, email: e.target.value })}
            />
            <input
              type="text"
              placeholder="Адрес доставки"
              required
              value={client.delivery_address}
              onChange={(e) => setClient({ ...client, delivery_address: e.target.value })}
            />
            <button type="submit" className="checkout-btn">
              Оформить заказ
            </button>
          </form>
        </>
      )}
    </div>
  );
}

export default CartPage;
