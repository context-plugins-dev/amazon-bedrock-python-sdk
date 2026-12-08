from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExtractionType(str, Enum):
    """Specifies whether the metadata value is extracted by the LLM or passed through deterministically from the
    event."""

    LLM_INFERRED = "LLM_INFERRED"
    STRICTLY_CONSISTENT = "STRICTLY_CONSISTENT"

    __str__ = str.__str__


ExtractionTypeOrStr: TypeAlias = Annotated[ExtractionType | str, open_enum_validator(ExtractionType)]
