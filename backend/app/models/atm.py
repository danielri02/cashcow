from decimal import Decimal

from sqlalchemy import CheckConstraint, ForeignKey, Integer, Numeric, String, Enum as SqlEnum
from sqlalchemy.orm import Mapped, mapped_column, relationship

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from app.models import Branch, ServiceCall
from app.models import Base, AtmStatus

class Atm(Base):
    __tablename__ = "atms"
    __table_args__ = (
        CheckConstraint("cash_level BETWEEN 0 AND 100", name="cash_level_range"),
    )
    LOW_CASH_THRESHOLD = 20

    id: Mapped[int] = mapped_column(primary_key=True)
    serial_number: Mapped[str] = mapped_column(String(30), nullable=False, unique=True)
    model: Mapped[str] = mapped_column(String(30), nullable=False)
    cash_level: Mapped[Decimal] = mapped_column(Numeric(5, 2),nullable=False)
    status: Mapped[AtmStatus] = mapped_column(
        SqlEnum(
            AtmStatus,
            name="atm_status",
            values_callable=lambda enums: [e.value for e in enums],
        ),
        nullable=False,
    )

    branch_id: Mapped[int] = mapped_column(Integer, ForeignKey("branches.id"),nullable=False)
    branch: Mapped[Branch] = relationship(back_populates="atms")
    service_calls: Mapped[list[ServiceCall]] = relationship(back_populates="atm")

    def is_active(self) -> bool:
        return self.status != AtmStatus.OFFLINE

    def is_low_cash(self, threshold: int | None = None) -> bool:
        threshold = Atm.LOW_CASH_THRESHOLD if threshold is None else threshold
        return self.cash_level < threshold

    def needs_maintenance(self):
        return self.status == AtmStatus.MAINTENANCE

    def __repr__(self) -> str: 
        return f"Atm(serial_number={self.serial_number})"
