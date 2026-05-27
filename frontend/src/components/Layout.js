import { Outlet, useNavigate } from 'react-router-dom';
import './styles/Layout.css';

function Layout() {
  const navigate = useNavigate();

  return (
    <div className="layout">
      <header className="header">
        <h1 className="header-title" onClick={() => navigate('/')}>
          Перевязочные материалы
        </h1>
        <div className="header-buttons">
          <button className="header-btn" onClick={() => navigate('/orders')}>
            Мои заказы
          </button>
          <button className="header-btn" onClick={() => navigate('/cart')}>
            Корзина
          </button>
        </div>
      </header>
      <main className="main">
        <Outlet />
      </main>
      <footer className="footer">
        <p>Онлайн-магазин перевязочных материалов 2026</p>
      </footer>
    </div>
  );
}

export default Layout;
