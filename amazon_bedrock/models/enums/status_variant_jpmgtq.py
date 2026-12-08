from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusVariantJpmgtq(str, Enum):
    """The current lifecycle status of the VPC configuration."""

    CREATING = "CREATING"
    CREATED = "CREATED"
    DELETING = "DELETING"
    CREATE_FAILED = "CREATE_FAILED"
    DELETE_FAILED = "DELETE_FAILED"

    __str__ = str.__str__


StatusVariantJpmgtqOrStr: TypeAlias = Annotated[StatusVariantJpmgtq | str, open_enum_validator(StatusVariantJpmgtq)]
