const API = process.env.REACT_APP_PATH_URL_API;

export async function fetchProductsByCategory(categoryId) {
  const response = await fetch(`${API}/product/by-category/${categoryId}/`);
  return response.json();
}

export async function fetchProduct(productId) {
  const response = await fetch(`${API}/product/${productId}/`);
  return response.json();
}
