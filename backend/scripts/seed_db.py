import asyncio
from app.database.session import AsyncSessionLocal

from app.models import Branch, Technician, Atm

async def seed_db():
    async with AsyncSessionLocal.begin() as session:
        b1 = Branch(name="abc",region="xyz",capacity=100,supervisor_id=1)
        b2 = Branch(name="def",region="xyz",capacity=30,supervisor_id=1)
        session.add_all([b1,b2])

        session.add_all([
            Technician(name="Alice",branch_id=1),
            Technician(name="Bob",branch_id=1),
            Technician(name="Charles",branch_id=2)
        ])
        session.add_all([
            Atm(serial_number="CAS-100",model="CAS-1",cash_level=23,branch_id=1,status="Operational"),
            Atm(serial_number="CAS-101",model="CAS-1",cash_level=72,branch_id=1,status="Maintenance"),
            Atm(serial_number="CAS-201",model="CAS-2",cash_level=99,branch_id=2,status="Operational"),
        ])


if __name__ == "__main__":
    asyncio.run(seed_db())
