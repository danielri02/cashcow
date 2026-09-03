from sqlalchemy import Integer, String, null
from sqlalchemy.orm import Mapped, mapped_column, relationship

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from app.models import Atm, Technician
from app.models import Base

class Branch(Base):
    __tablename__ = "branches"
    MAINTENANCE_THRESHOLD = 30

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(30), nullable=False, unique=True)
    region: Mapped[str] = mapped_column(String(30), nullable=False)
    capacity: Mapped[int] = mapped_column(Integer, nullable=False)
    supervisor_id: Mapped[int] = mapped_column(Integer, nullable=False)

    atms: Mapped[list[Atm]] = relationship(back_populates="branch")
    technicians: Mapped[list[Technician]] = relationship(back_populates="branch")

    def maintenance_pct(self) -> float:
        # exclude inactive?
        maintenance_mapped = [1.0 if atm.needs_maintenance() else 0.0 for atm in self.atms]
        return sum(maintenance_mapped) / len(maintenance_mapped) * 100.0

    def over_maintenance_threshold(self, threshold: int = 30) -> bool:
        return self.maintenance_pct() > threshold
