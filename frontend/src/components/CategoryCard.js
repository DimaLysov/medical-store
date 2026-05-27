import { useNavigate } from 'react-router-dom';
import './styles/CategoryCard.css';

function CategoryCard({ category }) {
  const navigate = useNavigate();

  return (
    <div className="category-card" onClick={() => navigate(`/category/${category.id}`)}>
      <h3 className="category-card-title">{category.name}</h3>
    </div>
  );
}

export default CategoryCard;
