from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action_guardrail_contextual_grounding_filter_config import (
    ActionGuardrailContextualGroundingFilterConfigOrStr,
)
from .enums.type_guardrail_contextual_grounding_filter_config import TypeGuardrailContextualGroundingFilterConfigOrStr


class GuardrailContextualGroundingFilterConfig(SdkBaseModel):
    type_: TypeGuardrailContextualGroundingFilterConfigOrStr = Field(alias="type")
    """The filter details for the guardrails contextual grounding filter."""

    threshold: float
    """The threshold details for the guardrails contextual grounding filter."""

    action: Optional[ActionGuardrailContextualGroundingFilterConfigOrStr] = UNSET
    """Specifies the action to take when content fails the contextual grounding evaluation. Supported values include:
    BLOCK – Block the content and replace it with blocked messaging. NONE – Take no action but return detection
    information in the trace response."""

    enabled: Optional[bool] = UNSET
    """Specifies whether to enable contextual grounding evaluation. When disabled, you aren't charged for the
    evaluation. The evaluation doesn't appear in the response."""


class GuardrailContextualGroundingFilterConfigDict(TypedDict):
    type_: TypeGuardrailContextualGroundingFilterConfigOrStr
    threshold: float
    action: NotRequired[ActionGuardrailContextualGroundingFilterConfigOrStr]
    enabled: NotRequired[bool]
