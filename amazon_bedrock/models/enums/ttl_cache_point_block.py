from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TtlCachePointBlock(str, Enum):
    """Optional TTL duration for cache entries. When specified, enables extended TTL caching with the specified
    duration. When omitted, uses type value for caching behavior."""

    _5M = "5m"
    _1H = "1h"

    __str__ = str.__str__


TtlCachePointBlockOrStr: TypeAlias = Annotated[TtlCachePointBlock | str, open_enum_validator(TtlCachePointBlock)]
