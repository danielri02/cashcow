from fastapi import APIRouter, Depends, HTTPException, Query,status
from sqlalchemy import delete, func, select

from app.database.session import AsyncSessionLocal
from app.models import Technician
from app.schemas.technician import ReportingLine, TechnicianCreate, TechnicianRead
from app.models.branch import Branch
from app.models.enums import ServiceStatus, UserRole
from app.models.service_call import ServiceCall
from app.models.user import User
from app.security.role import get_current_user, require_role

router = APIRouter(prefix="/technicians")


@router.get("", response_model=list[TechnicianRead])
async def get_technicians(_: User = Depends(get_current_user)):
    async with AsyncSessionLocal() as db:
        statement = select(Technician).order_by(Technician.id)
        result = await db.execute(statement)
    return list(result.scalars().all())

@router.put("/{technician_id:int}", response_model=TechnicianRead)
async def put_technician(technician_id: int, body: TechnicianCreate,_: User = Depends(require_role(UserRole.ADMIN_ROLE))):
    async with AsyncSessionLocal() as db:
        tech = await db.get(Technician, technician_id)
        if tech is None:
            raise HTTPException(404)
        for k, v in body.model_dump().items():
            setattr(tech, k, v)
        await db.commit()
    return tech


@router.post("", response_model=list[TechnicianRead], status_code=status.HTTP_201_CREATED)
async def post_technicians(body: list[TechnicianCreate],_: User = Depends(require_role(UserRole.ADMIN_ROLE))):
    async with AsyncSessionLocal() as db:
        techs = [Technician(**tech.model_dump()) for tech in body]
        db.add_all(techs)
        await db.commit()
    return techs


# @router.delete("", response_model=dict[str, int])
# async def delete_technicians(ids: list[int]):
#     async with AsyncSessionLocal() as db:
#         statement = delete(Technician).where(Technician.id.in_(ids))
#         result = await db.execute(statement)
#         await db.commit()
#     return {"deleted": result.rowcount}  # type: ignore


@router.get("/reporting-lines", response_model=list[ReportingLine])
async def get_reporting_lines(_: User = Depends(get_current_user)):
    async with AsyncSessionLocal() as db:
        statement = (
            select(
                Branch.supervisor_id.label("supervisor_id"),
                func.count(Technician.id.distinct()).label("technician_count")
            )
            .select_from(ServiceCall)
            .join(Technician, ServiceCall.technician_id == Technician.id)
            .join(Branch, Branch.id == Technician.branch_id)
            .where(
                (
                    ServiceCall.status == ServiceStatus.IN_PROGRESS
                    or ServiceCall.status == ServiceStatus.PENDING
                )
            )
            .group_by(Branch.supervisor_id)
            .order_by(Branch.supervisor_id)
        )
        result = await db.execute(statement)
    return list(result.mappings().all())

# @router.get("/reporting-lines/{supervisor_id}", response_model=list[ReportingLine])
# async def get_reporting_lines(supervisor_id: int):
#     async with AsyncSessionLocal() as db:
#         statement = (
#             select(
#                 ServiceCall.technician_id.distinct().label("technician_id"),
#                 Technician.name.label("technician_name"),
#             )
#             .join(Technician, ServiceCall.technician_id == Technician.id)
#             .join(Branch, Branch.id == Technician.branch_id)
#             .where(
#                 (
#                     ServiceCall.status == ServiceStatus.IN_PROGRESS
#                     or ServiceCall.status == ServiceStatus.PENDING
#                 )
#                 and Branch.supervisor_id == supervisor_id
#             )
#             .order_by(ServiceCall.technician_id)
#         )
#         result = await db.execute(statement)
#     return list(result.mappings().all())
