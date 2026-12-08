from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeBedrockAgentRuntimeGuardrailTopic(str, Enum):
    """The type details on a specific topic in the Guardrail."""

    DENY = "DENY"

    __str__ = str.__str__


TypeBedrockAgentRuntimeGuardrailTopicOrStr: TypeAlias = Annotated[
    TypeBedrockAgentRuntimeGuardrailTopic | str, open_enum_validator(TypeBedrockAgentRuntimeGuardrailTopic)
]
