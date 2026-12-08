from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusVariantFdprcm(str, Enum):
    """The status of the data source."""

    AVAILABLE = "AVAILABLE"
    DELETING = "DELETING"
    DELETE_UNSUCCESSFUL = "DELETE_UNSUCCESSFUL"
    CREATING = "CREATING"
    UPDATING = "UPDATING"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusVariantFdprcmOrStr: TypeAlias = Annotated[StatusVariantFdprcm | str, open_enum_validator(StatusVariantFdprcm)]
