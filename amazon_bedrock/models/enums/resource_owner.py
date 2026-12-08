from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourceOwner(str, Enum):
    SERVICE = "SERVICE"
    ACCOUNT = "ACCOUNT"

    __str__ = str.__str__


ResourceOwnerOrStr: TypeAlias = Annotated[ResourceOwner | str, open_enum_validator(ResourceOwner)]
