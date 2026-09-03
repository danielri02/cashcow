from fastapi import APIRouter,status
from sqlalchemy import select, func, case

from app.schemas.atm import AtmCreate, AtmRead, AtmReliabilityRatio
from app.database.session import AsyncSessionLocal
from app.models import Atm, AtmStatus
from app.models.enums import ServiceStatus
from app.models.service_call import ServiceCall

router = APIRouter(prefix="/atms")


@router.get("", response_model=list[AtmRead])
async def get_atms():
    async with AsyncSessionLocal() as db:
        statement = select(Atm).order_by(Atm.id)
        result = await db.execute(statement)
    return list(result.scalars().all())

@router.get("/{atm_id}", response_model=AtmRead)
async def get_atm_by_id(atm_id: int):
    async with AsyncSessionLocal() as db:
        atm = await db.get(Atm, atm_id)
    if atm is None:
        raise Exception  # TODO
    return atm


@router.post("",response_model=AtmRead,status_code=status.HTTP_201_CREATED)
async def post_atms(body: AtmCreate):
    async with AsyncSessionLocal() as db:
        atm = Atm(**body.model_dump())
        db.add(atm)
        await db.commit()
    return atm


@router.get("/low-cash-alerts", response_model=list[AtmRead])
async def low_cash_alerts():
    # TODO add threshold param
    async with AsyncSessionLocal() as db:
        statement = (
            select(Atm)
            .where(
                Atm.status != AtmStatus.OFFLINE
                and Atm.cash_level < Atm.LOW_CASH_THRESHOLD
            )
            .order_by(Atm.id)
        )
        result = await db.execute(statement)
    return list(result.scalars().all())

@router.get("/reliability-ratio", response_model=list[AtmReliabilityRatio])
async def reliability_ratio():
    async with AsyncSessionLocal() as db:
        completed_service = func.sum(
            case(
                (ServiceCall.status == ServiceStatus.COMPLETED, 1),
                else_=0,
            )
        )
        failed_service = func.sum(
            case(
                (ServiceCall.status == ServiceStatus.FAILED, 1),
                else_=0,
            )
        )
        statement = (
            select(
                Atm.model.label("atm_model"),
                completed_service.label("completed_service"),
                failed_service.label("failed_service"),
                case((failed_service > 0, completed_service / failed_service), else_=None).label("reliability_ratio"),
            )
            .select_from(Atm)
            .outerjoin(ServiceCall, ServiceCall.atm_id == Atm.id)
            .group_by(Atm.model)
            .order_by(Atm.model)
        )
        result = await db.execute(statement)
    return list(result.mappings().all())
