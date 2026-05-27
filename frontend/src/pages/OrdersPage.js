import { useState, useEffect } from 'react';
import { fetchOrders, cancelOrder } from '../api/order';
import './styles/OrdersPage.css';

function OrdersPage() {
  const [orders, setOrders] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  const loadOrders = () => {
    fetchOrders()
      .then((data) => setOrders(data))
      .catch((err) => setError(err.message))
      .finally(() => setLoading(false));
  };

  useEffect(() => { loadOrders(); }, []);

  const handleCancel = async (orderId) => {
    try {
      await cancelOrder(orderId);
      loadOrders();
    } catch (err) {
      setError(err.message);
    }
  };

  if (loading) return <p>Загрузка...</p>;
  if (error) return <p className="error">{error}</p>;

  const canCancel = (status) => status !== 'Отменён' && status !== 'Доставлен';

  return (
    <div className="orders-page">
      <h2>Мои заказы</h2>
      {orders.length === 0 ? (
        <p>Заказов пока нет</p>
      ) : (
        <div className="orders-list">
          {orders.map((order) => (
            <div key={order.id} className="order-card">
              <div className="order-header">
                <h3>Заказ #{order.id}</h3>
                <span className={`order-status status-${order.status === 'Доставлен' ? 'done' : order.status === 'Отменён' ? 'cancelled' : 'active'}`}>
                  {order.status}
                </span>
              </div>
              <p className="order-date">Дата: {order.order_date}</p>
              <p className="order-client">Клиент: {order.client?.full_name}</p>
              <div className="order-items">
                {order.items?.map((item) => (
                  <div key={item.id} className="order-item-row">
                    <span>{item.product_name}</span>
                    <span>{item.quantity} шт. x {item.price_at_sale} ₽</span>
                  </div>
                ))}
              </div>
              <div className="order-footer">
                <p className="order-total">Итого: {order.total_amount} ₽</p>
                {canCancel(order.status) && (
                  <button className="cancel-btn" onClick={() => handleCancel(order.id)}>
                    Отменить заказ
                  </button>
                )}
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}

export default OrdersPage;
