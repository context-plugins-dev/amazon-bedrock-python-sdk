from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionBedrockRuntimeGuardrailContextualGroundingFilter(str, Enum):
    """The action performed by the guardrails contextual grounding filter."""

    BLOCKED = "BLOCKED"
    NONE = "NONE"

    __str__ = str.__str__


ActionBedrockRuntimeGuardrailContextualGroundingFilterOrStr: TypeAlias = Annotated[
    ActionBedrockRuntimeGuardrailContextualGroundingFilter | str,
    open_enum_validator(ActionBedrockRuntimeGuardrailContextualGroundingFilter),
]
