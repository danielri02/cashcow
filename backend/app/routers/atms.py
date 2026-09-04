from fastapi import APIRouter, Depends, HTTPException,status
from sqlalchemy import select, func, case

from app.schemas.atm import AtmCreate, AtmRead, AtmReliabilityRatio
from app.database.session import AsyncSessionLocal
from app.models import Atm, AtmStatus
from app.models.enums import ServiceStatus, UserRole
from app.models.service_call import ServiceCall
from app.models.user import User
from app.security.role import get_current_user, require_role

router = APIRouter(prefix="/atms")


@router.get("", response_model=list[AtmRead])
async def get_atms(_: User = Depends(get_current_user)):
    async with AsyncSessionLocal() as db:
        statement = select(Atm).order_by(Atm.id)
        result = await db.execute(statement)
    return list(result.scalars().all())

@router.get("/{atm_id:int}", response_model=AtmRead)
async def get_atm_by_id(atm_id: int, _: User = Depends(get_current_user)):
    async with AsyncSessionLocal() as db:
        atm = await db.get(Atm, atm_id)
    if atm is None:
        raise Exception  # TODO
    return atm


@router.post("",response_model=list[AtmRead],status_code=status.HTTP_201_CREATED)
async def post_atms(body: list[AtmCreate], _: User = Depends(require_role(UserRole.ADMIN_ROLE))):
    async with AsyncSessionLocal() as db:
        atms = [Atm(**atm.model_dump()) for atm in body]
        db.add_all(atms)
        await db.commit()
    return atms

@router.put("/{atm_id:int}", response_model=AtmRead)
async def put_atm(atm_id: int, body: AtmCreate, _: User = Depends(require_role(UserRole.ADMIN_ROLE))):
    async with AsyncSessionLocal() as db:
        atm = await db.get(Atm, atm_id)
        if atm is None:
            raise HTTPException(404)
        for k, v in body.model_dump().items():
            setattr(atm, k, v)
        await db.commit()
    return atm

@router.get("/low-cash-alerts", response_model=list[AtmRead])
async def low_cash_alerts(_: User = Depends(get_current_user)):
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

@router.get("/reliability-ratios", response_model=list[AtmReliabilityRatio])
async def reliability_ratios(_: User = Depends(get_current_user)):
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
