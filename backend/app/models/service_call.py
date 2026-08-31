from sqlalchemy import ForeignKey, Integer, String, Enum as SqlEnum
from sqlalchemy.orm import Mapped, mapped_column, relationship

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from app.models import Atm, Technician, DiagnosticReport
from app.models import Base, ServicePriority, ServiceStatus

class ServiceCall(Base):
    __tablename__ = "service_calls"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(30),nullable=False,unique=True)
    atm_id: Mapped[int] = mapped_column(Integer,ForeignKey("atms.id"),nullable=False)
    technician_id: Mapped[int] = mapped_column(Integer,ForeignKey("technicians.id"),nullable=False)
    priority: Mapped[ServicePriority] = mapped_column(
        SqlEnum(
            ServicePriority,
            name="service_priority",
            values_callable=lambda enums: [e.value for e in enums],
        ),
        nullable=False
    )
    status: Mapped[ServiceStatus] = mapped_column(
        SqlEnum(
            ServiceStatus,
            name="service_status",
            values_callable=lambda enums: [e.value for e in enums],
        ),
        nullable=False
    )

    atm: Mapped[Atm] = relationship(back_populates="service_calls")
    technician: Mapped[Technician] = relationship(back_populates="service_calls")
    diagnostic_reports: Mapped[list[DiagnosticReport]] = relationship(back_populates="service_call")

    def is_active(self) -> bool:
        return (
            self.status == ServiceStatus.PENDING
            or self.status == ServiceStatus.IN_PROGRESS
        )

    def is_complete(self) -> bool: 
        return self.status == ServiceStatus.COMPLETED

    def is_failed(self) -> bool: 
        return self.status == ServiceStatus.FAILED

    def __repr__(self) -> str:
        return f"ServiceCall(id={self.id})"
