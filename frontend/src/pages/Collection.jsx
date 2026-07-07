import { useEffect, useState } from "react";
import { useParams, useSearchParams } from "react-router-dom";
import { useTranslation } from "react-i18next";
import { api } from "../api";
import { localized } from "../utils";
import ProductCard from "../components/ProductCard";

export default function Collection() {
  const { slug } = useParams();
  const [searchParams] = useSearchParams();
  const search = searchParams.get("search") || "";
  const { t, i18n } = useTranslation();
  const lang = i18n.resolvedLanguage;

  const [products, setProducts] = useState([]);
  const [category, setCategory] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    setLoading(true);
    if (slug) {
      api.getCategory(slug).then(setCategory).catch(() => setCategory(null));
    } else {
      setCategory(null);
    }
    api
      .getProducts({ category: slug, search })
      .then(setProducts)
      .catch(console.error)
      .finally(() => setLoading(false));
  }, [slug, search]);

  const title = category
    ? localized(category.name, lang)
    : search
      ? `"${search}"`
      : t("collection.all_products");

  return (
    <div className="section">
      <div className="collection-header">
        <h1>{title}</h1>
        <span className="muted">
          {products.length} {t("collection.products")}
        </span>
      </div>

      {loading ? (
        <p className="muted">…</p>
      ) : products.length === 0 ? (
        <p className="muted">{t("collection.no_products")}</p>
      ) : (
        <div className="product-grid">
          {products.map((p) => (
            <ProductCard key={p.id} product={p} />
          ))}
        </div>
      )}
    </div>
  );
}
