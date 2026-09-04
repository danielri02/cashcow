import asyncio
from math import log, sqrt
from random import randint
from app.database.session import AsyncSessionLocal

from app.models import Branch, Technician, Atm
from app.models.enums import AtmStatus, ServicePriority, ServiceStatus, UserRole
from app.models.service_call import ServiceCall
from app.models.diagnostic_report import DiagnosticReport
from datetime import datetime, timezone
from app.models.user import User
from app.security.password import hash_password

date_start = int(datetime(2000, 1, 1, tzinfo=timezone.utc).timestamp())
date_end = int(datetime.now(timezone.utc).timestamp())

def randchars(n: int = 1):
    return "".join([chr(ord("A") + randint(0, 25)) for _ in range(n)])

def randdigits(n: int = 1):
    return "".join([str(randint(0, 9)) for _ in range(n)])

def randselect(values: list):
    return values[randint(0, len(values) - 1)]


async def seed_db(n_atms: int = 1000):
    n_regions = int(log(n_atms))
    n_branches = int(n_atms / 20)
    n_techs = int(sqrt(n_atms))
    n_models = int(2*log(n_atms))
    n_service_calls = int(n_atms*2)

    regions = list(set(randchars(2) for _ in range(n_regions)))
    branches = list(set(f"{randchars(5)} Bank" for _ in range(n_branches)))
    models = list(set(f"{randchars(1)}{randdigits(2)}" for _ in range(n_models)))
    techs = list(set(randchars(5) for _ in range(n_techs)))
    atms = list(set(f"{randchars(3)}-{randdigits(3)}" for _ in range(n_atms)))
    service_calls = list(set(f"{randchars(6)} Service" for _ in range(n_service_calls)))

    async with AsyncSessionLocal.begin() as session:
        session.add_all(
            Branch(
                name=b_name,
                region=randselect(regions),
                capacity=randint(1, 100),
                supervisor_id=randint(1, n_regions * 2),
            )
            for b_name in branches
        )

        session.add_all(
            Technician(name=t_name, branch_id=randint(1, len(branches)))
            for t_name in techs
        )

        session.add_all(
            Atm(
                serial_number=sn,
                model=randselect(models),
                cash_level=hash(sn) % 101,
                branch_id=randint(1, len(branches)),
                status=(
                    AtmStatus.LOW_CASH
                    if hash(sn) % 101 < Atm.LOW_CASH_THRESHOLD
                    else randselect(
                        (3 * [AtmStatus.OPERATIONAL])
                        + [AtmStatus.OFFLINE, AtmStatus.MAINTENANCE]
                    )
                ),
            )
            for sn in atms
        )

        session.add_all(
            ServiceCall(
                title=s_title,
                atm_id=randint(1, len(atms)),
                technician_id=randint(1, len(techs)),
                priority=randselect(ServicePriority.values()),
                status=randselect(ServiceStatus.values()),
            )
            for s_title in service_calls
        )

        session.add_all(
            DiagnosticReport(
                service_id=randint(1, len(service_calls)),
                file_url="aws.com/"+str(i),  # TODO
                notes=f"{randchars(5)} {randchars(5)} {randchars(5)}",
                timestamp=datetime.fromtimestamp(randint(date_start,date_end))
            )
            for i in range(len(service_calls))
        )

        session.add_all(
            [
                User(username="admin", hashed_password=hash_password("admin"), role=UserRole.ADMIN_ROLE),
                User(username="technician", hashed_password=hash_password("technician"), role=UserRole.TECHNICIAN_ROLE),
                User(username="auditor", hashed_password=hash_password("auditor"), role=UserRole.AUDITOR_ROLE),
            ]
        )


if __name__ == "__main__":
    asyncio.run(seed_db())
