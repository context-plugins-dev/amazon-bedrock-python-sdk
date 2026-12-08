from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionBedrockAgentRuntimeGuardrailRegexFilter(str, Enum):
    """The action details for the regex filter used in the Guardrail."""

    BLOCKED = "BLOCKED"
    ANONYMIZED = "ANONYMIZED"

    __str__ = str.__str__


ActionBedrockAgentRuntimeGuardrailRegexFilterOrStr: TypeAlias = Annotated[
    ActionBedrockAgentRuntimeGuardrailRegexFilter | str,
    open_enum_validator(ActionBedrockAgentRuntimeGuardrailRegexFilter),
]
