from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.database import Base, engine
from app.routers import cart, categories, products


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create tables on startup (use Alembic for real migrations in production).
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(title="Party Expert API", version="1.0.0", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(categories.router)
app.include_router(products.router)
app.include_router(cart.router)


@app.get("/api/health", tags=["health"])
def health():
    return {"status": "ok"}
