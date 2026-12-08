from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionGuardrailContextualGroundingFilterConfig(str, Enum):
    """Specifies the action to take when content fails the contextual grounding evaluation. Supported values include:
    BLOCK – Block the content and replace it with blocked messaging. NONE – Take no action but return detection
    information in the trace response."""

    BLOCK = "BLOCK"
    NONE = "NONE"

    __str__ = str.__str__


ActionGuardrailContextualGroundingFilterConfigOrStr: TypeAlias = Annotated[
    ActionGuardrailContextualGroundingFilterConfig | str,
    open_enum_validator(ActionGuardrailContextualGroundingFilterConfig),
]
