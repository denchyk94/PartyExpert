// Helper to read a translated field ({ en, sk, es, uk }) using the active language.
export function localized(field, language, fallback = "en") {
  if (!field) return "";
  return field[language] || field[fallback] || Object.values(field)[0] || "";
}

export function formatPrice(amount, currency = "EUR", language = "en") {
  try {
    return new Intl.NumberFormat(language, { style: "currency", currency }).format(amount);
  } catch {
    return `${amount.toFixed(2)} ${currency}`;
  }
}
