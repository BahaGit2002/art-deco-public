from fastapi import FastAPI
from fastapi_cache import FastAPICache
from fastapi_cache.backends.redis import RedisBackend
from fastapi_pagination import add_pagination
from sqladmin import Admin
from redis import asyncio as aioredis

from routers.catalog import router as catalog
from routers.portfolio import router as portfolio
from routers.message import router as message
from admin.catalog import CatalogAdmin, CatalogImageAdmin
from admin.portfolio import PortfolioAdmin, PortfolioImageAdmin
from database import engine

app = FastAPI()
admin = Admin(app, engine)


@app.on_event("startup")
async def startup():
    redis = aioredis.from_url(
        "redis://localhost:6379", encoding="utf-8", decode_responses=True
    )
    FastAPICache.init(RedisBackend(redis), prefix="cache")


add_pagination(app)
app.include_router(catalog)
app.include_router(portfolio)
app.include_router(message)
admin.add_view(CatalogAdmin)
admin.add_view(CatalogImageAdmin)
admin.add_view(PortfolioAdmin)
admin.add_view(PortfolioImageAdmin)
