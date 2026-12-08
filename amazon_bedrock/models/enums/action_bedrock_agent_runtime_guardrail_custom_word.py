from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionBedrockAgentRuntimeGuardrailCustomWord(str, Enum):
    """The action details for the custom word filter in the Guardrail."""

    BLOCKED = "BLOCKED"

    __str__ = str.__str__


ActionBedrockAgentRuntimeGuardrailCustomWordOrStr: TypeAlias = Annotated[
    ActionBedrockAgentRuntimeGuardrailCustomWord | str,
    open_enum_validator(ActionBedrockAgentRuntimeGuardrailCustomWord),
]
