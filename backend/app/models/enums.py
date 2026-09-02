
from enum import Enum


class _StrEnum(str, Enum):
    @classmethod
    def enums(cls):
        return [e for e in cls]

    @classmethod
    def values(cls):
        return [e.value for e in cls]

class AtmStatus(_StrEnum):
    OPERATIONAL = "Operational"
    LOW_CASH = "Low-Cash"
    MAINTENANCE = "Maintenance"
    OFFLINE = "Offline"

class ServiceStatus(_StrEnum):
    PENDING = "Pending"
    IN_PROGRESS = "In-Progress"
    COMPLETED = "Completed"
    FAILED = "Failed"

class ServicePriority(_StrEnum):
    LOW = "Low"
    MEDIUM = "Medium"
    CRITICAL = "Critical"

class UserRole(_StrEnum):
    ADMIN_ROLE = "AdminRole"
    TECHNICIAN_ROLE = "TechnicianRole"
    AUDITOR_ROLE = "AuditorRole"
