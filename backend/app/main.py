

from fastapi import FastAPI

from app.routers import branches
from app.routers import atms

app = FastAPI(
    title="CashCow",
    description="CashCow Management",
    version="0.1.0"
)

app.include_router(branches.router)
app.include_router(atms.router)

@app.get("/health")
async def health_check() -> dict[str,str]:
    return {"status":"ok"}
