from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusUpdateRetrievalInstructionResponse(str, Enum):
    """Whether the instruction can be used. An update never lowers status. Unchanged from the previous value on this
    response."""

    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


StatusUpdateRetrievalInstructionResponseOrStr: TypeAlias = Annotated[
    StatusUpdateRetrievalInstructionResponse | str, open_enum_validator(StatusUpdateRetrievalInstructionResponse)
]
