from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusListRetrievalInstructions(str, Enum):
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


StatusListRetrievalInstructionsOrStr: TypeAlias = Annotated[
    StatusListRetrievalInstructions | str, open_enum_validator(StatusListRetrievalInstructions)
]
