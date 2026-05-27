const API = process.env.REACT_APP_PATH_URL_API;

export async function fetchCategories() {
  const response = await fetch(`${API}/category/`);
  return response.json();
}
