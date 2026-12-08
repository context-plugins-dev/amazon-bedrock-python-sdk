from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeGuardrailContextualGroundingFilter(str, Enum):
    """The filter type details for the guardrails contextual grounding filter."""

    GROUNDING = "GROUNDING"
    RELEVANCE = "RELEVANCE"

    __str__ = str.__str__


TypeGuardrailContextualGroundingFilterOrStr: TypeAlias = Annotated[
    TypeGuardrailContextualGroundingFilter | str, open_enum_validator(TypeGuardrailContextualGroundingFilter)
]
