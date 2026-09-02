from pydantic import BaseModel, ConfigDict, Field

from app.models.enums import ServicePriority, ServiceStatus


class ServiceCallBase(BaseModel):
    title: str = Field(min_length=1,max_length=30)
    atm_id: int
    technician_id: int
    priority: ServicePriority
    status: ServiceStatus


class ServiceCallCreate(ServiceCallBase):
    pass


class ServiceCallRead(ServiceCallBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

class ColocationDiscrepancyRead(BaseModel):
    service_call_id: int
    atm_branch_id: int
    technician_branch_id: int
    service_priority: ServicePriority
    service_status: ServiceStatus

