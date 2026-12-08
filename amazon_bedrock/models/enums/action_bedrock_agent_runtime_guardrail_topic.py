from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionBedrockAgentRuntimeGuardrailTopic(str, Enum):
    """The action details on a specific topic in the Guardrail."""

    BLOCKED = "BLOCKED"

    __str__ = str.__str__


ActionBedrockAgentRuntimeGuardrailTopicOrStr: TypeAlias = Annotated[
    ActionBedrockAgentRuntimeGuardrailTopic | str, open_enum_validator(ActionBedrockAgentRuntimeGuardrailTopic)
]
