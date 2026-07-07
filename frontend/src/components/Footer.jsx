import { useTranslation } from "react-i18next";

export default function Footer() {
  const { t } = useTranslation();
  const year = new Date().getFullYear();
  return (
    <footer className="footer">
      <div className="footer-inner">
        <div>
          <strong>🎈 {t("brand")}</strong>
          <p>{t("footer.tagline")}</p>
        </div>
        <small>
          © {year} {t("brand")}. {t("footer.rights")}
        </small>
      </div>
    </footer>
  );
}
