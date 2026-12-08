from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InputActionGuardrailRegexConfig(str, Enum):
    """Specifies the action to take when harmful content is detected in the input. Supported values include: BLOCK –
    Block the content and replace it with blocked messaging. NONE – Take no action but return detection information in
    the trace response."""

    BLOCK = "BLOCK"
    ANONYMIZE = "ANONYMIZE"
    NONE = "NONE"

    __str__ = str.__str__


InputActionGuardrailRegexConfigOrStr: TypeAlias = Annotated[
    InputActionGuardrailRegexConfig | str, open_enum_validator(InputActionGuardrailRegexConfig)
]
