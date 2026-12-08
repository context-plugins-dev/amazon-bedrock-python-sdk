from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CategoryGuardrailChecksPromptAttackCategoryConfig(str, Enum):
    """The prompt attack category to evaluate."""

    JAILBREAK = "JAILBREAK"
    PROMPT_INJECTION = "PROMPT_INJECTION"
    PROMPT_LEAKAGE = "PROMPT_LEAKAGE"

    __str__ = str.__str__


CategoryGuardrailChecksPromptAttackCategoryConfigOrStr: TypeAlias = Annotated[
    CategoryGuardrailChecksPromptAttackCategoryConfig | str,
    open_enum_validator(CategoryGuardrailChecksPromptAttackCategoryConfig),
]
