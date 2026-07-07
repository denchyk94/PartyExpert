# Party Expert — Backend (FastAPI)

See the root [README.md](../README.md) for full setup. Quick start:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
python -m app.seed
uvicorn app.main:app --reload --port 8000
```

## Endpoints

| Method | Path                     | Description                     |
| ------ | ------------------------ | ------------------------------- |
| GET    | `/api/health`            | Health check                    |
| GET    | `/api/categories`        | List categories                 |
| GET    | `/api/categories/{slug}` | Get one category                |
| GET    | `/api/products`          | List products (`category`, `search`) |
| GET    | `/api/products/{slug}`   | Get one product                 |
| GET    | `/api/cart`              | Get current cart                |
| POST   | `/api/cart/items`        | Add item                        |
| PATCH  | `/api/cart/items/{id}`   | Update item quantity            |
| DELETE | `/api/cart/items/{id}`   | Remove item                     |
| DELETE | `/api/cart`              | Clear cart                      |

Cart requests are scoped by the `X-Session-Id` request header.
