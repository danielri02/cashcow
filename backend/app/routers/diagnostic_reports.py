
from fastapi import APIRouter, status
from sqlalchemy import select

from app.database.session import AsyncSessionLocal
from app.models import DiagnosticReport
from app.schemas.diagnostic_report import DiagnosticReportCreate, DiagnosticReportRead

router = APIRouter(prefix="/diagnostic-reports")


@router.get("", response_model=list[DiagnosticReportRead])
async def get_diagnostic_reports():
    async with AsyncSessionLocal() as db:
        statement = select(DiagnosticReport).order_by(DiagnosticReport.id)
        result = await db.execute(statement)
    return list(result.scalars().all())

@router.post("", response_model=DiagnosticReportRead, status_code=status.HTTP_201_CREATED)
async def post_diagnostic_report(body: DiagnosticReportCreate):
    # TODO upload to aws
    async with AsyncSessionLocal() as db:
        report = DiagnosticReport(**body.model_dump())
        db.add(report)
        await db.commit()
    return report

