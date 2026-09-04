from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import select, func

from app.database.session import AsyncSessionLocal
from app.models import ServiceCall, Atm, Technician
from app.schemas.service_call import ColocationDiscrepancy, ServiceCallCreate, ServiceCallRead
from app.models.enums import ServiceStatus, UserRole
from app.models.user import User
from app.security.role import get_current_user, require_role

router = APIRouter(prefix="/service-calls")


@router.get("", response_model=list[ServiceCallRead])
async def get_service_calls(_: User = Depends(get_current_user)):
    async with AsyncSessionLocal() as db:
        statement = select(ServiceCall).order_by(ServiceCall.id)
        result = await db.execute(statement)
    return list(result.scalars().all())

@router.post("",response_model=list[ServiceCallRead],status_code=status.HTTP_201_CREATED)
async def post_service_calls(body: list[ServiceCallCreate],_: User = Depends(require_role(UserRole.ADMIN_ROLE))):
    async with AsyncSessionLocal() as db:
        service_calls = [ServiceCall(**service_call.model_dump()) for service_call in body]
        db.add_all(service_calls)
        await db.commit()
    return service_calls

@router.put("/{service_call_id:int}", response_model=ServiceCallRead)
async def put_service_call(service_call_id: int, body: ServiceCallCreate,_: User = Depends(require_role(UserRole.ADMIN_ROLE))):
    async with AsyncSessionLocal() as db:
        service_call = await db.get(ServiceCall, service_call_id)
        if service_call is None:
            raise HTTPException(404)
        for k, v in body.model_dump().items():
            setattr(service_call, k, v)
        await db.commit()
    return service_call

@router.patch("/{service_call_id:int}/status", response_model=ServiceCallRead)
async def patch_service_status(service_call_id: int, body:ServiceCallCreate,_: User = Depends(require_role(UserRole.ADMIN_ROLE,UserRole.TECHNICIAN_ROLE))):
    async with AsyncSessionLocal() as db:
        service_call = await db.get(ServiceCall, service_call_id)
        if service_call is None:
            raise HTTPException(404)
        dump = body.model_dump()
        setattr(service_call, "status", dump["status"])
        await db.commit()
    return service_call



# @router.post("", response_model=ServiceCallRead, status_code=status.HTTP_201_CREATED)
# async def post_service_calls(body: ServiceCallCreate):
#     async with AsyncSessionLocal() as db:
#         service_call = ServiceCall(**body.model_dump())
#         db.add(service_call)
#         await db.commit()
#     return service_call


@router.get("/colocation-discrepancies", response_model=list[ColocationDiscrepancy])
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

