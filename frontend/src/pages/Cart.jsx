import { Link } from "react-router-dom";
import { useTranslation } from "react-i18next";
import { useCart } from "../context/CartContext";
import { localized, formatPrice } from "../utils";

export default function Cart() {
  const { t, i18n } = useTranslation();
  const lang = i18n.resolvedLanguage;
  const { cart, loading, updateItem, removeItem, clear } = useCart();

  if (loading) {
    return <div className="section"><p className="muted">…</p></div>;
  }

  if (!cart.items.length) {
    return (
      <div className="section cart-empty">
        <h1>{t("cart.title")}</h1>
        <p className="muted">{t("cart.empty")}</p>
        <Link to="/shop" className="btn btn-primary">
          {t("cart.continue_shopping")}
        </Link>
      </div>
    );
  }

  return (
    <div className="section">
      <h1>{t("cart.title")}</h1>
      <div className="cart-layout">
        <div className="cart-items">
          {cart.items.map((item) => (
            <div key={item.id} className="cart-item">
              <img
                src={item.product.image_url}
                alt={localized(item.product.name, lang)}
              />
              <div className="cart-item-info">
                <Link to={`/products/${item.product.slug}`}>
                  {localized(item.product.name, lang)}
                </Link>
                <span className="muted">
                  {formatPrice(item.product.price, item.product.currency, lang)}
                </span>
              </div>
              <input
                type="number"
                min="1"
                value={item.quantity}
                onChange={(e) => updateItem(item.id, Math.max(1, Number(e.target.value)))}
                className="cart-qty"
              />
              <span className="cart-line-total">
                {formatPrice(item.line_total, item.product.currency, lang)}
              </span>
              <button className="btn-link" onClick={() => removeItem(item.id)}>
                {t("cart.remove")}
              </button>
            </div>
          ))}
          <button className="btn-link" onClick={clear}>
            {t("cart.clear")}
          </button>
        </div>

        <aside className="cart-summary">
          <div className="summary-row">
            <span>{t("cart.subtotal")}</span>
            <strong>{formatPrice(cart.total, "EUR", lang)}</strong>
          </div>
          <button className="btn btn-primary btn-lg" disabled title={t("cart.checkout_disabled")}>
            {t("cart.checkout")}
          </button>
          <p className="muted checkout-note">{t("cart.checkout_disabled")}</p>
        </aside>
      </div>
    </div>
  );
}
