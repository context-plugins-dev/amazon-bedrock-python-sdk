from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Access(str, Enum):
    """Whether to allow or deny access."""

    ALLOW = "ALLOW"
    DENY = "DENY"

    __str__ = str.__str__


AccessOrStr: TypeAlias = Annotated[Access | str, open_enum_validator(Access)]
