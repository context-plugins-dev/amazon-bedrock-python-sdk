from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionBedrockRuntimeGuardrailContentFilter(str, Enum):
    """The guardrail action."""

    BLOCKED = "BLOCKED"
    NONE = "NONE"

    __str__ = str.__str__


ActionBedrockRuntimeGuardrailContentFilterOrStr: TypeAlias = Annotated[
    ActionBedrockRuntimeGuardrailContentFilter | str, open_enum_validator(ActionBedrockRuntimeGuardrailContentFilter)
]
