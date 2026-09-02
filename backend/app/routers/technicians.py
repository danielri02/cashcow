from fastapi import APIRouter, Query,status
from sqlalchemy import select

from app.database.session import AsyncSessionLocal
from app.models import Technician
from app.schemas.technician import ReportingLine, TechnicianCreate, TechnicianRead
from app.models.branch import Branch
from app.models.enums import ServiceStatus
from app.models.service_call import ServiceCall

router = APIRouter(prefix="/technicians")


@router.get("", response_model=list[TechnicianRead])
async def get_technicians():
    async with AsyncSessionLocal() as db:
        statement = select(Technician).order_by(Technician.id)
        result = await db.execute(statement)
    return list(result.scalars().all())


@router.post("", response_model=TechnicianRead, status_code=status.HTTP_201_CREATED)
async def post_technicians(body: TechnicianCreate):
    async with AsyncSessionLocal() as db:
        technician = Technician(**body.model_dump())
        db.add(technician)
        await db.commit()
    return technician


@router.get("/reporting-lines/{supervisor_id}", response_model=list[ReportingLine])
async def get_reporting_lines(supervisor_id: int):
    async with AsyncSessionLocal() as db:
        statement = (
            select(
                ServiceCall.technician_id.distinct().label("technician_id"),
                Technician.name.label("technician_name"),
            )
            .join(Technician, ServiceCall.technician_id == Technician.id)
            .join(Branch, Branch.id == Technician.branch_id)
            .where(
                (
                    ServiceCall.status == ServiceStatus.IN_PROGRESS
                    or ServiceCall.status == ServiceStatus.PENDING
                )
                and Branch.supervisor_id == supervisor_id
            )
            .order_by(ServiceCall.technician_id)
        )
        result = await db.execute(statement)
    return list(result.mappings().all())
