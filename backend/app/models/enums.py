

from enum import Enum


class AtmStatus(str, Enum):
    OPERATIONAL = "Operational"
    LOW_CASH = "Low-Cash"
    MAINTENANCE = "Maintenance"
    OFFLINE = "Offline"


class ServiceStatus(str, Enum):
    PENDING = "Pending"
    IN_PROGRESS = "In-Progress"
    COMPLETED = "Completed"
    FAILED = "Failed"

class ServicePriority(str, Enum):
    LOW = "Low"
    MEDIUM = "Medium"
    CRITICAL = "Critical"


class UserRole(str, Enum):
    ADMIN_ROLE = "AdminRole"
    TECHNICIAN_ROLE = "TechnicianRole"
    AUDITOR_ROLE = "AuditorRole"
