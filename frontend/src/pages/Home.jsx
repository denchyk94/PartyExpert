import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { useTranslation } from "react-i18next";
import { api } from "../api";
import { localized } from "../utils";
import ProductCard from "../components/ProductCard";

export default function Home() {
  const { t, i18n } = useTranslation();
  const lang = i18n.resolvedLanguage;
  const [categories, setCategories] = useState([]);
  const [products, setProducts] = useState([]);

  useEffect(() => {
    api.getCategories().then(setCategories).catch(console.error);
    api.getProducts().then((p) => setProducts(p.slice(0, 8))).catch(console.error);
  }, []);

  return (
    <div>
      <section className="hero">
        <div className="hero-content">
          <h1>{t("home.hero_title")}</h1>
          <p>{t("home.hero_subtitle")}</p>
          <Link to="/shop" className="btn btn-primary btn-lg">
            {t("home.shop_now")}
          </Link>
        </div>
      </section>

      <section className="section">
        <h2>{t("categories.title")}</h2>
        <div className="category-grid">
          {categories.map((c) => (
            <Link key={c.id} to={`/collections/${c.slug}`} className="category-card">
              <img src={c.image_url} alt={localized(c.name, lang)} loading="lazy" />
              <span>{localized(c.name, lang)}</span>
            </Link>
          ))}
        </div>
      </section>

      <section className="section">
        <h2>{t("home.featured")}</h2>
        <div className="product-grid">
          {products.map((p) => (
            <ProductCard key={p.id} product={p} />
          ))}
        </div>
      </section>
    </div>
  );
}
