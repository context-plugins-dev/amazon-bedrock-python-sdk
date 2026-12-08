from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ParsingModality(str, Enum):
    """Specifies whether to enable parsing of multimodal data, including both text and/or images."""

    MULTIMODAL = "MULTIMODAL"

    __str__ = str.__str__


ParsingModalityOrStr: TypeAlias = Annotated[ParsingModality | str, open_enum_validator(ParsingModality)]
