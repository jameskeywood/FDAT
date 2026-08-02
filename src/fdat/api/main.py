from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from fdat.api.routers.symbols import symbols_router
from fdat.api.routers.prices import prices_router
from fdat.api.routers.recommendations import recommendations_router
from fdat.api.routers.articles import articles_router


app = FastAPI(
    title="FDAT API",
    version="0.1.0",
)


app.include_router(symbols_router, prefix="/api/symbols", tags=["Symbols"])
app.include_router(prices_router, prefix="/api/prices", tags=["Prices"])
app.include_router(recommendations_router, prefix="/api/recommendations", tags=["Recommendations"])
app.include_router(articles_router, prefix="/api/articles", tags=["Articles"])

frontend = Path(__file__).parent.parent / "frontend"

app.mount("/css", StaticFiles(directory=frontend / "css"), name="css")
app.mount("/js", StaticFiles(directory=frontend / "js"), name="js")
app.mount("/vendor", StaticFiles(directory=frontend / "vendor"), name="vendor")


@app.get("/")
def index():
    return FileResponse(frontend / "index.html")


@app.get("/health")
def health():
    return {"status": "ok"}

