const API = process.env.REACT_APP_PATH_URL_API;

export async function getCart() {
  const response = await fetch(`${API}/cart/`);
  const data = await response.json();
  return data.map((item) => ({
    id: item.id,
    productId: item.product,
    name: item.product_name,
    price: parseFloat(item.product_price),
    quantity: item.quantity,
  }));
}

export async function addToCart(product, quantity) {
  await fetch(`${API}/cart/`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ product: product.id, quantity }),
  });
}

export async function updateCartItem(cartItemId, quantity) {
  if (quantity <= 0) {
    await removeFromCart(cartItemId);
    return;
  }
  await fetch(`${API}/cart/${cartItemId}/`, {
    method: 'PATCH',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ quantity }),
  });
}

export async function removeFromCart(cartItemId) {
  await fetch(`${API}/cart/${cartItemId}/`, { method: 'DELETE' });
}

export async function clearCart() {
  await fetch(`${API}/cart/clear/`, { method: 'DELETE' });
}
