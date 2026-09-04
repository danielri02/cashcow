from fastapi import APIRouter, Depends, File, HTTPException, UploadFile, status
from sqlalchemy import select

from app.database.session import AsyncSessionLocal
from app.models import DiagnosticReport
from app.schemas.diagnostic_report import DiagnosticReportCreate, DiagnosticReportRead
from app.models.user import User
from app.security.role import get_current_user, require_role
from app.models.enums import UserRole
from app.database.bucket import s3_upload

router = APIRouter(prefix="/diagnostic-reports")


@router.get("", response_model=list[DiagnosticReportRead])
async def get_diagnostic_reports(_: User = Depends(get_current_user)):
    async with AsyncSessionLocal() as db:
        statement = select(DiagnosticReport).order_by(DiagnosticReport.id)
        result = await db.execute(statement)
    return list(result.scalars().all())


@router.post("", response_model=DiagnosticReportRead, status_code=status.HTTP_201_CREATED)
async def upload_file(
    file: UploadFile = File(...),
    _: User = Depends(require_role(UserRole.ADMIN_ROLE, UserRole.TECHNICIAN_ROLE)),
):
    url = s3_upload(file)
    async with AsyncSessionLocal() as db:
        report = DiagnosticReport(file_url=url)
        db.add(report)
        await db.commit()
    return report


@router.put("/{report_id:int}", response_model=DiagnosticReportRead)
async def put_report(
    report_id: int,
    body: DiagnosticReportCreate,
    _: User = Depends(require_role(UserRole.ADMIN_ROLE, UserRole.TECHNICIAN_ROLE)),
):
    async with AsyncSessionLocal() as db:
        report = await db.get(DiagnosticReport, report_id)
        if report is None:
            raise HTTPException(404)
        for k, v in body.model_dump().items():
            setattr(report, k, v)
        await db.commit()
    return report


# @router.post("", response_model=DiagnosticReportRead, status_code=status.HTTP_201_CREATED)
# async def post_diagnostic_report(body: DiagnosticReportCreate):
#     # TODO upload to aws
#     async with AsyncSessionLocal() as db:
#         report = DiagnosticReport(**body.model_dump())
#         db.add(report)
#         await db.commit()
#     return report
