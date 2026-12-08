from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeBedrockAgentRuntimeGuardrailManagedWord(str, Enum):
    """The type details for the managed word filter in the Guardrail."""

    PROFANITY = "PROFANITY"

    __str__ = str.__str__


TypeBedrockAgentRuntimeGuardrailManagedWordOrStr: TypeAlias = Annotated[
    TypeBedrockAgentRuntimeGuardrailManagedWord | str, open_enum_validator(TypeBedrockAgentRuntimeGuardrailManagedWord)
]
