from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionBedrockRuntimeGuardrailTopic(str, Enum):
    """The action the guardrail should take when it intervenes on a topic."""

    BLOCKED = "BLOCKED"
    NONE = "NONE"

    __str__ = str.__str__


ActionBedrockRuntimeGuardrailTopicOrStr: TypeAlias = Annotated[
    ActionBedrockRuntimeGuardrailTopic | str, open_enum_validator(ActionBedrockRuntimeGuardrailTopic)
]
