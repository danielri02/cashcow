
from fastapi import APIRouter,status
from sqlalchemy import select

from app.schemas.atm import AtmCreate, AtmRead
from app.database.session import AsyncSessionLocal
from app.models import Atm

router = APIRouter(prefix="/atms")


@router.get("", response_model=list[AtmRead])
async def get_branches():
    async with AsyncSessionLocal() as db:
        statement = select(Atm).order_by(Atm.id)
        result = await db.execute(statement)
    return list(result.scalars().all())

@router.post("",response_model=AtmRead,status_code=status.HTTP_201_CREATED)
async def post_branch(body: AtmCreate):
    async with AsyncSessionLocal() as db:
        atm = Atm(**body.model_dump())
        db.add(atm)
        await db.commit()
    return atm

