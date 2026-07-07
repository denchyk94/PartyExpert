import { createContext, useCallback, useContext, useEffect, useState } from "react";
import { api } from "../api";

const CartContext = createContext(null);

export function CartProvider({ children }) {
  const [cart, setCart] = useState({ items: [], total: 0, item_count: 0 });
  const [loading, setLoading] = useState(true);

  const refresh = useCallback(async () => {
    try {
      const data = await api.getCart();
      setCart(data);
    } catch (err) {
      console.error("Failed to load cart", err);
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    refresh();
  }, [refresh]);

  const addToCart = useCallback(async (productId, quantity = 1) => {
    const data = await api.addToCart(productId, quantity);
    setCart(data);
  }, []);

  const updateItem = useCallback(async (itemId, quantity) => {
    const data = await api.updateCartItem(itemId, quantity);
    setCart(data);
  }, []);

  const removeItem = useCallback(async (itemId) => {
    const data = await api.removeCartItem(itemId);
    setCart(data);
  }, []);

  const clear = useCallback(async () => {
    const data = await api.clearCart();
    setCart(data);
  }, []);

  return (
    <CartContext.Provider
      value={{ cart, loading, addToCart, updateItem, removeItem, clear, refresh }}
    >
      {children}
    </CartContext.Provider>
  );
}

export function useCart() {
  const ctx = useContext(CartContext);
  if (!ctx) throw new Error("useCart must be used within a CartProvider");
  return ctx;
}
