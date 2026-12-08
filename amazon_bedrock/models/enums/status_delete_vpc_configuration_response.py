from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDeleteVpcConfigurationResponse(str, Enum):
    """The current status of the VPC configuration. Immediately after a delete request this is DELETING."""

    CREATING = "CREATING"
    CREATED = "CREATED"
    DELETING = "DELETING"
    CREATE_FAILED = "CREATE_FAILED"
    DELETE_FAILED = "DELETE_FAILED"

    __str__ = str.__str__


StatusDeleteVpcConfigurationResponseOrStr: TypeAlias = Annotated[
    StatusDeleteVpcConfigurationResponse | str, open_enum_validator(StatusDeleteVpcConfigurationResponse)
]
