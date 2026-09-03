from fastapi import APIRouter,status
from sqlalchemy import case, select, func

from app.schemas.branch import BranchCreate, BranchRead, MaintenanceFlag
from app.database.session import AsyncSessionLocal
from app.models import Branch, Atm, AtmStatus

router = APIRouter(prefix="/branches")


@router.get("", response_model=list[BranchRead])
async def get_branches():
    async with AsyncSessionLocal() as db:
        statement = select(Branch).order_by(Branch.id)
        result = await db.execute(statement)
    return list(result.scalars().all())

@router.post("",response_model=BranchRead,status_code=status.HTTP_201_CREATED)
async def post_branch(body: BranchCreate):
    async with AsyncSessionLocal() as db:
        branch = Branch(**body.model_dump())
        db.add(branch)
        await db.commit()
    return branch


@router.get("/maintenance-flags", response_model=list[MaintenanceFlag])
async def maintenace_flags():
    async with AsyncSessionLocal() as db:
        pct_maintenance = func.avg(
            case(
                (Atm.status == AtmStatus.MAINTENANCE, 100.0),
                else_=0.0,
            )
        )
        statement = (
            select(
                Atm.branch_id,
                pct_maintenance.label("pct_maintenance"),
            )
            .group_by(Atm.branch_id)
            .having(pct_maintenance > Branch.MAINTENANCE_THRESHOLD)
        )
        result = await db.execute(statement)
    return list(result.mappings().all())
