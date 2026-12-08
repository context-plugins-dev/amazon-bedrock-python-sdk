from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DetectionMode(str, Enum):
    """Mode for sensitive data detection"""

    DETECTION = "DETECTION"
    DETECTION_AND_REDACTION = "DETECTION_AND_REDACTION"

    __str__ = str.__str__


DetectionModeOrStr: TypeAlias = Annotated[DetectionMode | str, open_enum_validator(DetectionMode)]
