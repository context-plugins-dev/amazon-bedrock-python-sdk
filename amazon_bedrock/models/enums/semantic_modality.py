from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SemanticModality(str, Enum):
    """Detected semantic modality"""

    DOCUMENT = "DOCUMENT"
    IMAGE = "IMAGE"
    AUDIO = "AUDIO"
    VIDEO = "VIDEO"

    __str__ = str.__str__


SemanticModalityOrStr: TypeAlias = Annotated[SemanticModality | str, open_enum_validator(SemanticModality)]
