from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeGuardrailContextualGroundingFilterConfig(str, Enum):
    """The filter details for the guardrails contextual grounding filter."""

    GROUNDING = "GROUNDING"
    RELEVANCE = "RELEVANCE"

    __str__ = str.__str__


TypeGuardrailContextualGroundingFilterConfigOrStr: TypeAlias = Annotated[
    TypeGuardrailContextualGroundingFilterConfig | str,
    open_enum_validator(TypeGuardrailContextualGroundingFilterConfig),
]
