from fastapi import APIRouter, Depends, HTTPException,status
from sqlalchemy import case, select, func

from app.schemas.branch import BranchCreate, BranchRead, MaintenanceFlag
from app.database.session import AsyncSessionLocal
from app.models import Branch, Atm, AtmStatus
from app.models.user import User
from app.security.role import get_current_user, require_role
from app.models.enums import UserRole

router = APIRouter(prefix="/branches")


@router.get("", response_model=list[BranchRead])
async def get_branches(_: User = Depends(get_current_user)):
    async with AsyncSessionLocal() as db:
        statement = select(Branch).order_by(Branch.id)
        result = await db.execute(statement)
    return list(result.scalars().all())

@router.post("",response_model=list[BranchRead],status_code=status.HTTP_201_CREATED)
async def post_branches(body: list[BranchCreate], _: User = Depends(require_role(UserRole.ADMIN_ROLE))):
    async with AsyncSessionLocal() as db:
        branches = [Branch(**branch.model_dump()) for branch in body]
        db.add_all(branches)
        await db.commit()
    return branches

@router.put("/{branch_id:int}", response_model=BranchRead)
async def put_branch(branch_id: int, body: BranchCreate,_: User = Depends(require_role(UserRole.ADMIN_ROLE))):
    async with AsyncSessionLocal() as db:
        branch = await db.get(Branch, branch_id)
        if branch is None:
            raise HTTPException(404)
        for k, v in body.model_dump().items():
            setattr(branch, k, v)
        await db.commit()
    return branch

@router.get("/maintenance-flags", response_model=list[MaintenanceFlag])
async def maintenace_flags(_: User = Depends(get_current_user)):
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
