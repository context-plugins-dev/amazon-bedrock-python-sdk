from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action_guardrail_contextual_grounding_filter import ActionGuardrailContextualGroundingFilterOrStr
from .enums.type_guardrail_contextual_grounding_filter import TypeGuardrailContextualGroundingFilterOrStr


class GuardrailContextualGroundingFilter(SdkBaseModel):
    type_: TypeGuardrailContextualGroundingFilterOrStr = Field(alias="type")
    """The filter type details for the guardrails contextual grounding filter."""

    threshold: float
    """The threshold details for the guardrails contextual grounding filter."""

    action: Optional[ActionGuardrailContextualGroundingFilterOrStr] = UNSET
    """The action to take when content fails the contextual grounding evaluation. Supported values include: BLOCK –
    Block the content and replace it with blocked messaging. NONE – Take no action but return detection information in
    the trace response."""

    enabled: Optional[bool] = UNSET
    """Indicates whether contextual grounding is enabled for evaluation. When disabled, you aren't charged for the
    evaluation. The evaluation doesn't appear in the response."""


class GuardrailContextualGroundingFilterDict(TypedDict):
    type_: TypeGuardrailContextualGroundingFilterOrStr
    threshold: float
    action: NotRequired[ActionGuardrailContextualGroundingFilterOrStr]
    enabled: NotRequired[bool]
