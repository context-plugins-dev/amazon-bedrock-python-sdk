from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Ttl(str, Enum):
    """TTL duration for these cached tokens"""

    _5M = "5m"
    _1H = "1h"

    __str__ = str.__str__


TtlOrStr: TypeAlias = Annotated[Ttl | str, open_enum_validator(Ttl)]
