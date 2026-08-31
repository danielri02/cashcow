from fastapi import APIRouter,status
from sqlalchemy import select

from app.schemas.branch import BranchCreate, BranchRead
from app.database.session import AsyncSessionLocal
from app.models.branch import Branch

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


# @router.put("")
