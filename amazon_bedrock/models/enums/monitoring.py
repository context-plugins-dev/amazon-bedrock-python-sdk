from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Monitoring(str, Enum):
    """The monitoring level for the instances."""

    BASIC = "BASIC"
    DETAILED = "DETAILED"

    __str__ = str.__str__


MonitoringOrStr: TypeAlias = Annotated[Monitoring | str, open_enum_validator(Monitoring)]
