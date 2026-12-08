from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InputActionGuardrailContentFilterConfig(str, Enum):
    """Specifies the action to take when harmful content is detected. Supported values include: BLOCK – Block the
    content and replace it with blocked messaging. NONE – Take no action but return detection information in the trace
    response."""

    BLOCK = "BLOCK"
    NONE = "NONE"

    __str__ = str.__str__


InputActionGuardrailContentFilterConfigOrStr: TypeAlias = Annotated[
    InputActionGuardrailContentFilterConfig | str, open_enum_validator(InputActionGuardrailContentFilterConfig)
]
