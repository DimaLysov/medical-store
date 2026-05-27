import './styles/CartItem.css';

function CartItem({ item, onUpdate, onRemove }) {
  return (
    <div className="cart-item">
      <div className="cart-item-info">
        <h4 className="cart-item-name">{item.name}</h4>
        <p className="cart-item-price">{item.price} ₽ / шт.</p>
      </div>
      <div className="cart-item-controls">
        <button onClick={() => onUpdate(item.id, item.quantity - 1)}>−</button>
        <span className="cart-item-qty">{item.quantity}</span>
        <button onClick={() => onUpdate(item.id, item.quantity + 1)}>+</button>
      </div>
      <p className="cart-item-total">{(item.price * item.quantity).toFixed(2)} ₽</p>
      <button className="cart-item-remove" onClick={() => onRemove(item.id)}>
        Удалить
      </button>
    </div>
  );
}

export default CartItem;
