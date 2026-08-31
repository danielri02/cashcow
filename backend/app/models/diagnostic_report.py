from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Integer, String, Enum as SqlEnum, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from app.models import ServiceCall
from app.models import Base

class DiagnosticReport(Base):
    __tablename__ = "diagnostic_reports"

    id: Mapped[int] = mapped_column(primary_key=True)
    file_url: Mapped[str] = mapped_column(Text, nullable=False, unique=True)
    notes: Mapped[str] = mapped_column(Text, nullable=True)
    timestamp: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())

    service_id: Mapped[int] = mapped_column(Integer, ForeignKey("service_calls.id"), nullable=False)
    service_call: Mapped[ServiceCall] = relationship(back_populates="diagnostic_reports")

    def __repr__(self) -> str:
        return f"DiagnosticReport(id={self.id}, service_id={self.service_id}, file_url={self.file_url})"
