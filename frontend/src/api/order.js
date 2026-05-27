const API = process.env.REACT_APP_PATH_URL_API;

export async function fetchOrders() {
  const response = await fetch(`${API}/order/`);
  return response.json();
}

export async function cancelOrder(orderId) {
  const response = await fetch(`${API}/order/${orderId}/cancel/`, {method: 'POST',});
  return response.json();
}

export async function createOrder(clientData) {
  const response = await fetch(`${API}/order/`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ client: clientData }),
  });
  if (!response.ok) {
    const data = await response.json();
    throw new Error(data.non_field_errors?.[0] || 'Ошибка оформления заказа');
  }
  return response.json();
}
