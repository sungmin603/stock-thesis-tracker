from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import ai, portfolio, stocks, thesis
from app.core.config import settings
from app.core.logging import configure_logging

configure_logging()

app = FastAPI(
    title="Stock Thesis Tracker API",
    version="0.1.0",
    description="Decision-support API for tracking user-owned investment theses.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}


app.include_router(stocks.router, prefix="/api")
app.include_router(ai.router, prefix="/api")
app.include_router(thesis.router, prefix="/api")
app.include_router(portfolio.router, prefix="/api")
