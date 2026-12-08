from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionBedrockAgentRuntimeGuardrailContentFilter(str, Enum):
    """The action placed on the content by the Guardrail filter."""

    BLOCKED = "BLOCKED"

    __str__ = str.__str__


ActionBedrockAgentRuntimeGuardrailContentFilterOrStr: TypeAlias = Annotated[
    ActionBedrockAgentRuntimeGuardrailContentFilter | str,
    open_enum_validator(ActionBedrockAgentRuntimeGuardrailContentFilter),
]
