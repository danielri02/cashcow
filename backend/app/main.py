import os
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from sqlalchemy.exc import IntegrityError

from app.routers import branches,atms,technicians,service_calls,diagnostic_reports
from app.routers import auth

app = FastAPI(
    title="CashCow",
    description="CashCow Management Center",
    version="0.1.0"
)

FRONTEND_ORIGIN = os.environ.get("FRONTEND_ORIGIN", "http://localhost:5173")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[FRONTEND_ORIGIN],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(branches.router)
app.include_router(atms.router)
app.include_router(technicians.router)
app.include_router(service_calls.router)
app.include_router(diagnostic_reports.router)
app.include_router(auth.router)


@app.get("/health")
async def health_check() -> dict[str,str]:
    return {"status":"ok"}

# exceptions
@app.exception_handler(IntegrityError)
async def integrity_error_handler(request: Request, exc: IntegrityError) -> JSONResponse:
    return JSONResponse(
        {"detail": "A database constraint was violated"}, status_code=409
    )

@app.exception_handler(Exception)
async def unhandled_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    return JSONResponse({"detail": "An unexpected error has occurred"}, status_code=500)
