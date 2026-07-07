import { Link } from "react-router-dom";
import { useTranslation } from "react-i18next";
import { useCart } from "../context/CartContext";
import { localized, formatPrice } from "../utils";

export default function ProductCard({ product }) {
  const { t, i18n } = useTranslation();
  const { addToCart } = useCart();
  const lang = i18n.resolvedLanguage;

  const onAdd = async (e) => {
    e.preventDefault();
    e.stopPropagation();
    await addToCart(product.id, 1);
  };

  return (
    <Link to={`/products/${product.slug}`} className="product-card">
      <div className="product-image">
        <img src={product.image_url} alt={localized(product.name, lang)} loading="lazy" />
      </div>
      <div className="product-body">
        <h3>{localized(product.name, lang)}</h3>
        <div className="product-footer">
          <span className="price">{formatPrice(product.price, product.currency, lang)}</span>
          <button className="btn btn-primary btn-sm" onClick={onAdd} disabled={product.stock <= 0}>
            {product.stock > 0 ? t("product.add_to_cart") : t("product.out_of_stock")}
          </button>
        </div>
      </div>
    </Link>
  );
}
