from pydantic import BaseModel, ConfigDict, Field


class TechnicianBase(BaseModel):
    name: str = Field(min_length=1, max_length=30)
    branch_id: int

class TechnicianCreate(TechnicianBase):
    pass

class TechnicianRead(TechnicianBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

class ReportingLine(BaseModel):
    supervisor_id: int
    technician_count: int

# class ReportingLine(BaseModel):
#     technician_id: int
#     technician_name: str


