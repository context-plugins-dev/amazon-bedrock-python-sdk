from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionBedrockAgentRuntimeGuardrailManagedWord(str, Enum):
    """The action details for the managed word filter in the Guardrail."""

    BLOCKED = "BLOCKED"

    __str__ = str.__str__


ActionBedrockAgentRuntimeGuardrailManagedWordOrStr: TypeAlias = Annotated[
    ActionBedrockAgentRuntimeGuardrailManagedWord | str,
    open_enum_validator(ActionBedrockAgentRuntimeGuardrailManagedWord),
]
