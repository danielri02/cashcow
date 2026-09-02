from fastapi import FastAPI

from app.routers import branches,atms,technicians,service_calls,diagnostic_reports

app = FastAPI(
    title="CashCow",
    description="CashCow Operations Command",
    version="0.1.0"
)

app.include_router(branches.router)
app.include_router(atms.router)
app.include_router(technicians.router)
app.include_router(service_calls.router)
app.include_router(diagnostic_reports.router)


@app.get("/health")
async def health_check() -> dict[str,str]:
    return {"status":"ok"}
