import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { useTranslation } from "react-i18next";
import { useCart } from "../context/CartContext";
import LanguageSwitcher from "./LanguageSwitcher";

export default function Navbar() {
  const { t } = useTranslation();
  const { cart } = useCart();
  const navigate = useNavigate();
  const [term, setTerm] = useState("");

  const onSearch = (e) => {
    e.preventDefault();
    const q = term.trim();
    navigate(q ? `/shop?search=${encodeURIComponent(q)}` : "/shop");
  };

  return (
    <header className="navbar">
      <div className="navbar-inner">
        <Link to="/" className="brand">
          <span className="brand-icon" aria-hidden>🎈</span>
          {t("brand")}
        </Link>

        <form className="search" onSubmit={onSearch}>
          <input
            type="search"
            value={term}
            onChange={(e) => setTerm(e.target.value)}
            placeholder={t("nav.search_placeholder")}
          />
          <button type="submit" aria-label="Search">🔍</button>
        </form>

        <nav className="nav-links">
          <Link to="/">{t("nav.home")}</Link>
          <Link to="/shop">{t("nav.shop")}</Link>
          <LanguageSwitcher />
          <Link to="/cart" className="cart-link">
            🛒 {t("nav.cart")}
            {cart.item_count > 0 && <span className="cart-badge">{cart.item_count}</span>}
          </Link>
        </nav>
      </div>
    </header>
  );
}
