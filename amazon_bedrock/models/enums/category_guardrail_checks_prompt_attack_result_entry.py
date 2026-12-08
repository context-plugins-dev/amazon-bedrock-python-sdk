from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CategoryGuardrailChecksPromptAttackResultEntry(str, Enum):
    """The prompt attack category that was evaluated."""

    JAILBREAK = "JAILBREAK"
    PROMPT_INJECTION = "PROMPT_INJECTION"
    PROMPT_LEAKAGE = "PROMPT_LEAKAGE"

    __str__ = str.__str__


CategoryGuardrailChecksPromptAttackResultEntryOrStr: TypeAlias = Annotated[
    CategoryGuardrailChecksPromptAttackResultEntry | str,
    open_enum_validator(CategoryGuardrailChecksPromptAttackResultEntry),
]
