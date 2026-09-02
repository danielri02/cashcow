from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field

from app.models.enums import AtmStatus


class AtmBase(BaseModel):
    serial_number: str = Field(min_length=1,max_length=30)
    model: str = Field(min_length=1,max_length=30)
    cash_level: Decimal = Field(ge=0,le=100)
    status: AtmStatus
    branch_id: int

class AtmCreate(AtmBase):
    pass

class AtmRead(AtmBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

class AtmReliabilityRatio(BaseModel):
    atm_model: str
    completed_service: int
    failed_service: int
    reliability_ratio: Decimal | None
