from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RedactionMaskMode(str, Enum):
    """Mode for redacting detected PII"""

    PII = "PII"
    ENTITY_TYPE = "ENTITY_TYPE"

    __str__ = str.__str__


RedactionMaskModeOrStr: TypeAlias = Annotated[RedactionMaskMode | str, open_enum_validator(RedactionMaskMode)]
