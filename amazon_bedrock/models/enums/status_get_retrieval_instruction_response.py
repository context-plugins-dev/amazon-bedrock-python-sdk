from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusGetRetrievalInstructionResponse(str, Enum):
    """Specifies whether you can use the instruction. You can resolve only an ACTIVE instruction at retrieval time.
    Monotone: INACTIVE to ACTIVE once, never back. Numbered versions are always ACTIVE."""

    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


StatusGetRetrievalInstructionResponseOrStr: TypeAlias = Annotated[
    StatusGetRetrievalInstructionResponse | str, open_enum_validator(StatusGetRetrievalInstructionResponse)
]
