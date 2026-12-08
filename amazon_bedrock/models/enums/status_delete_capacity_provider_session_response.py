from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDeleteCapacityProviderSessionResponse(str, Enum):
    """The current status of the capacity provider session. When the status is Deleting, the session is being deleted
    and is not available. When the status is Deleted, the session is no longer available."""

    PROVISIONING = "Provisioning"
    DEPROVISIONING = "Deprovisioning"
    ACTIVE = "Active"
    DELETING = "Deleting"
    DELETED = "Deleted"
    STOPPED = "Stopped"

    __str__ = str.__str__


StatusDeleteCapacityProviderSessionResponseOrStr: TypeAlias = Annotated[
    StatusDeleteCapacityProviderSessionResponse | str, open_enum_validator(StatusDeleteCapacityProviderSessionResponse)
]
