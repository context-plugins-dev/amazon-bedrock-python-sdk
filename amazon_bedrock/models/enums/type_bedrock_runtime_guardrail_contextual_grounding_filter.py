from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeBedrockRuntimeGuardrailContextualGroundingFilter(str, Enum):
    """The contextual grounding filter type."""

    GROUNDING = "GROUNDING"
    RELEVANCE = "RELEVANCE"

    __str__ = str.__str__


TypeBedrockRuntimeGuardrailContextualGroundingFilterOrStr: TypeAlias = Annotated[
    TypeBedrockRuntimeGuardrailContextualGroundingFilter | str,
    open_enum_validator(TypeBedrockRuntimeGuardrailContextualGroundingFilter),
]
