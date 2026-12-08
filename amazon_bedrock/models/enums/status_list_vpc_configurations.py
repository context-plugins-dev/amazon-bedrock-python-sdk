from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusListVpcConfigurations(str, Enum):
    CREATING = "CREATING"
    CREATED = "CREATED"
    DELETING = "DELETING"
    CREATE_FAILED = "CREATE_FAILED"
    DELETE_FAILED = "DELETE_FAILED"

    __str__ = str.__str__


StatusListVpcConfigurationsOrStr: TypeAlias = Annotated[
    StatusListVpcConfigurations | str, open_enum_validator(StatusListVpcConfigurations)
]
