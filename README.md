# Party Expert

A multilingual party-supplies e-commerce demo — balloons, decorations and party
goods for kids and adults. Inspired by party-expert.com.

- **Frontend:** React (Vite) + React Router + react-i18next
- **Backend:** Python (FastAPI) + SQLAlchemy
- **Database:** PostgreSQL
- **Languages:** English, Slovak, Spanish, Ukrainian
- **Cart:** session-based cart (no payment / checkout is intentionally disabled)

```
PartyExpert/
├── backend/            FastAPI application
│   └── app/
│       ├── main.py     App + CORS + routers
│       ├── models.py   SQLAlchemy models (Category, Product, Cart, CartItem)
│       ├── routers/    products, categories, cart endpoints
│       └── seed.py     Sample categories + products
├── frontend/           React (Vite) single-page app
│   └── src/
│       ├── pages/      Home, Collection, ProductPage, Cart
│       ├── components/ Navbar, Footer, ProductCard, LanguageSwitcher
│       ├── locales/    en / sk / es / uk translations
│       └── context/    CartContext
└── docker-compose.yml  Local PostgreSQL
```

## Prerequisites

- Python 3.11+
- Node.js 18+
- Docker (for PostgreSQL) — or a local PostgreSQL instance

## 1. Start the database

```powershell
docker compose up -d
```

This starts PostgreSQL on `localhost:5433` (5432 is avoided in case you already
run a local PostgreSQL) with database/user/password all set to `partyexpert`.

## 2. Run the backend

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
python -m app.seed          # create tables + load sample data
uvicorn app.main:app --reload --port 8000
```

API docs: http://localhost:8000/docs

## 3. Run the frontend

```powershell
cd frontend
npm install
npm run dev
```

App: http://localhost:5173 (API requests are proxied to the backend on port 8000).

## Language support

Switch languages from the selector in the navbar. Product and category names /
descriptions are stored per-language in the database and returned as
`{ en, sk, es, uk }` objects; the UI picks the active language and falls back to
English.

## Cart

The cart is identified by a random session id stored in `localStorage` and sent
via the `X-Session-Id` header — no login required. Checkout / payment is
deliberately disabled for now.
