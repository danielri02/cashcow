from sqlalchemy import ForeignKey, Integer, String, Enum as SqlEnum
from sqlalchemy.orm import Mapped, mapped_column, relationship

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from app.models import Branch, ServiceCall
from app.models import Base

class Technician(Base):
    __tablename__ = "technicians"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(30), nullable=False)
    branch_id: Mapped[int] = mapped_column(Integer,ForeignKey("branches.id"),nullable=False)

    branch: Mapped[Branch] = relationship(back_populates="technicians")
    service_calls: Mapped[list[ServiceCall]] = relationship(back_populates="technician")

    def supervisor_id(self) -> int:
        return self.branch.supervisor_id

    def has_service_call(self) -> bool:
        return any(call.is_active() for call in self.service_calls)

    def __repr__(self) -> str:
        return f"Technician(id={self.id})"
