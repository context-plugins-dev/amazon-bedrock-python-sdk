from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action_guardrail_regex import ActionGuardrailRegexOrStr
from .enums.input_action_guardrail_regex import InputActionGuardrailRegexOrStr
from .enums.output_action_guardrail_regex import OutputActionGuardrailRegexOrStr


class GuardrailRegex(SdkBaseModel):
    name: str
    """The name of the regular expression for the guardrail."""

    description: Optional[str] = UNSET
    """The description of the regular expression for the guardrail."""

    pattern: str
    """The pattern of the regular expression configured for the guardrail."""

    action: ActionGuardrailRegexOrStr
    """The action taken when a match to the regular expression is detected."""

    input_action: Optional[InputActionGuardrailRegexOrStr] = Field(default=UNSET, alias="inputAction")
    """The action to take when harmful content is detected in the input. Supported values include: BLOCK – Block the
    content and replace it with blocked messaging. NONE – Take no action but return detection information in the trace
    response."""

    output_action: Optional[OutputActionGuardrailRegexOrStr] = Field(default=UNSET, alias="outputAction")
    """The action to take when harmful content is detected in the output. Supported values include: BLOCK – Block the
    content and replace it with blocked messaging. NONE – Take no action but return detection information in the trace
    response."""

    input_enabled: Optional[bool] = Field(default=UNSET, alias="inputEnabled")
    """Indicates whether guardrail evaluation is enabled on the input. When disabled, you aren't charged for the
    evaluation. The evaluation doesn't appear in the response."""

    output_enabled: Optional[bool] = Field(default=UNSET, alias="outputEnabled")
    """Indicates whether guardrail evaluation is enabled on the output. When disabled, you aren't charged for the
    evaluation. The evaluation doesn't appear in the response."""


class GuardrailRegexDict(TypedDict):
    name: str
    description: NotRequired[str]
    pattern: str
    action: ActionGuardrailRegexOrStr
    input_action: NotRequired[InputActionGuardrailRegexOrStr]
    output_action: NotRequired[OutputActionGuardrailRegexOrStr]
    input_enabled: NotRequired[bool]
    output_enabled: NotRequired[bool]
