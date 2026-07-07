import { useEffect, useState } from "react";
import { Link, useParams } from "react-router-dom";
import { useTranslation } from "react-i18next";
import { api } from "../api";
import { useCart } from "../context/CartContext";
import { localized, formatPrice } from "../utils";

export default function ProductPage() {
  const { slug } = useParams();
  const { t, i18n } = useTranslation();
  const lang = i18n.resolvedLanguage;
  const { addToCart } = useCart();

  const [product, setProduct] = useState(null);
  const [quantity, setQuantity] = useState(1);
  const [added, setAdded] = useState(false);

  useEffect(() => {
    api.getProduct(slug).then(setProduct).catch(console.error);
  }, [slug]);

  if (!product) {
    return <div className="section"><p className="muted">…</p></div>;
  }

  const onAdd = async () => {
    await addToCart(product.id, quantity);
    setAdded(true);
    setTimeout(() => setAdded(false), 1500);
  };

  return (
    <div className="section product-detail">
      <Link to={`/collections/${product.category_slug}`} className="back-link">
        ← {t("product.back_to_shop")}
      </Link>
      <div className="product-detail-grid">
        <div className="product-detail-image">
          <img src={product.image_url} alt={localized(product.name, lang)} />
        </div>
        <div className="product-detail-info">
          <h1>{localized(product.name, lang)}</h1>
          <div className="price price-lg">
            {formatPrice(product.price, product.currency, lang)}
          </div>
          <p className={product.stock > 0 ? "in-stock" : "out-stock"}>
            {product.stock > 0 ? t("product.in_stock") : t("product.out_of_stock")}
          </p>

          <div className="qty-row">
            <label htmlFor="qty">{t("product.quantity")}</label>
            <input
              id="qty"
              type="number"
              min="1"
              value={quantity}
              onChange={(e) => setQuantity(Math.max(1, Number(e.target.value)))}
            />
          </div>

          <button
            className="btn btn-primary btn-lg"
            onClick={onAdd}
            disabled={product.stock <= 0}
          >
            {added ? "✓" : t("product.add_to_cart")}
          </button>

          <div className="product-description">
            <h3>{t("product.description")}</h3>
            <p>{localized(product.description, lang)}</p>
          </div>
        </div>
      </div>
    </div>
  );
}
