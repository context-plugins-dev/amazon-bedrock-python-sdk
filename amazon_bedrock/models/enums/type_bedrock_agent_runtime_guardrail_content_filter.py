from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeBedrockAgentRuntimeGuardrailContentFilter(str, Enum):
    """The type of content detected in the filter by the Guardrail."""

    INSULTS = "INSULTS"
    HATE = "HATE"
    SEXUAL = "SEXUAL"
    VIOLENCE = "VIOLENCE"
    MISCONDUCT = "MISCONDUCT"
    PROMPT_ATTACK = "PROMPT_ATTACK"

    __str__ = str.__str__


TypeBedrockAgentRuntimeGuardrailContentFilterOrStr: TypeAlias = Annotated[
    TypeBedrockAgentRuntimeGuardrailContentFilter | str,
    open_enum_validator(TypeBedrockAgentRuntimeGuardrailContentFilter),
]
