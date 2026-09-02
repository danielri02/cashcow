from fastapi import APIRouter, Query, status
from sqlalchemy import select, func

from app.database.session import AsyncSessionLocal
from app.models import ServiceCall, Atm, Technician
from app.schemas.service_call import ColocationDiscrepancyRead, ServiceCallCreate, ServiceCallRead
from app.models.enums import ServiceStatus

router = APIRouter(prefix="/service-calls")


@router.get("", response_model=list[ServiceCallRead])
async def get_service_calls():
    async with AsyncSessionLocal() as db:
        statement = select(ServiceCall).order_by(ServiceCall.id)
        result = await db.execute(statement)
    return list(result.scalars().all())


@router.post("", response_model=ServiceCallRead, status_code=status.HTTP_201_CREATED)
async def post_service_calls(body: ServiceCallCreate):
    async with AsyncSessionLocal() as db:
        service_call = ServiceCall(**body.model_dump())
        db.add(service_call)
        await db.commit()
    return service_call


@router.get("/colocation-discrepancies", response_model=list[ColocationDiscrepancyRead])
async def get_colocation_discrepancies():
    async with AsyncSessionLocal() as db:
        statement = (
            select(
                ServiceCall.id.label("service_call_id"),
                Atm.branch_id.label("atm_branch_id"),
                Technician.branch_id.label("technician_branch_id"),
                ServiceCall.priority.label("service_priority"),
                ServiceCall.status.label("service_status"),
            )
            .join(Atm, Atm.id == ServiceCall.atm_id)
            .join(Technician, Technician.id == ServiceCall.technician_id)
            .where(Atm.branch_id != Technician.branch_id)
            .order_by(ServiceCall.id)
        )
        result = await db.execute(statement)
    return list(result.mappings().all())


@router.get(
    "/completion-failure-ratio-by-atm-model", response_model=list[ServiceCallRead]
)
async def get_ratio_by_model():
    async with AsyncSessionLocal() as db:
        statement = (
            select(func.count())
            .join(Atm, Atm.id == ServiceCall.atm_id)
            .where(
                ServiceCall.status == ServiceStatus.COMPLETED
                or ServiceCall.status == ServiceStatus.FAILED
            )
            .group_by(Atm.model)
        )
        result = await db.execute(statement)
    return list(result.mappings().all())
