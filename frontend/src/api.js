// Lightweight API client for the Party Expert backend.
// A per-browser session id identifies the cart (no login required).

const SESSION_KEY = "pe_session_id";

function getSessionId() {
  let id = localStorage.getItem(SESSION_KEY);
  if (!id) {
    id = crypto.randomUUID().replace(/-/g, "");
    localStorage.setItem(SESSION_KEY, id);
  }
  return id;
}

async function request(path, options = {}) {
  const res = await fetch(`/api${path}`, {
    ...options,
    headers: {
      "Content-Type": "application/json",
      "X-Session-Id": getSessionId(),
      ...(options.headers || {}),
    },
  });
  if (!res.ok) {
    const message = await res.text();
    throw new Error(`API ${res.status}: ${message}`);
  }
  if (res.status === 204) return null;
  return res.json();
}

export const api = {
  getCategories: () => request("/categories"),
  getCategory: (slug) => request(`/categories/${slug}`),
  getProducts: (params = {}) => {
    const query = new URLSearchParams(
      Object.entries(params).filter(([, v]) => v != null && v !== "")
    ).toString();
    return request(`/products${query ? `?${query}` : ""}`);
  },
  getProduct: (slug) => request(`/products/${slug}`),
  getCart: () => request("/cart"),
  addToCart: (productId, quantity = 1) =>
    request("/cart/items", {
      method: "POST",
      body: JSON.stringify({ product_id: productId, quantity }),
    }),
  updateCartItem: (itemId, quantity) =>
    request(`/cart/items/${itemId}`, {
      method: "PATCH",
      body: JSON.stringify({ quantity }),
    }),
  removeCartItem: (itemId) => request(`/cart/items/${itemId}`, { method: "DELETE" }),
  clearCart: () => request("/cart", { method: "DELETE" }),
};
