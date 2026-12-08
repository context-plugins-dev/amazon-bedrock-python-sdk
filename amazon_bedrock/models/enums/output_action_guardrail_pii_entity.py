from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OutputActionGuardrailPiiEntity(str, Enum):
    """The action to take when harmful content is detected in the output. Supported values include: BLOCK – Block the
    content and replace it with blocked messaging. ANONYMIZE – Mask the content and replace it with identifier tags.
    NONE – Take no action but return detection information in the trace response."""

    BLOCK = "BLOCK"
    ANONYMIZE = "ANONYMIZE"
    NONE = "NONE"

    __str__ = str.__str__


OutputActionGuardrailPiiEntityOrStr: TypeAlias = Annotated[
    OutputActionGuardrailPiiEntity | str, open_enum_validator(OutputActionGuardrailPiiEntity)
]
