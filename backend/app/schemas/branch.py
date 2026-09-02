from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class BranchBase(BaseModel):
    name: str = Field(min_length=1, max_length=30)
    region: str = Field(min_length=1, max_length=30)
    capacity: int
    supervisor_id: int

class BranchCreate(BranchBase):
    pass

class BranchRead(BranchBase):
    id: int
    model_config = ConfigDict(from_attributes=True)


class MaintenanceFlag(BaseModel):
    branch_id: int
    pct_maintenance: Decimal = Field(ge=0, le=100)
