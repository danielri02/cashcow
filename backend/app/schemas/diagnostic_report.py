from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class DiagnosticReportBase(BaseModel):
    file_url: str
    notes: str
    timestamp: datetime #??
    service_id: int


class DiagnosticReportCreate(DiagnosticReportBase):
    pass


class DiagnosticReportRead(DiagnosticReportBase):
    id: int
    model_config = ConfigDict(from_attributes=True)
