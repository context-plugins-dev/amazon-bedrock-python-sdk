from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action_guardrail_regex_config import ActionGuardrailRegexConfigOrStr
from .enums.input_action_guardrail_regex_config import InputActionGuardrailRegexConfigOrStr
from .enums.output_action_guardrail_regex_config import OutputActionGuardrailRegexConfigOrStr


class GuardrailRegexConfig(SdkBaseModel):
    name: str
    """The name of the regular expression to configure for the guardrail."""

    description: Optional[str] = UNSET
    """The description of the regular expression to configure for the guardrail."""

    pattern: str
    """The regular expression pattern to configure for the guardrail."""

    action: ActionGuardrailRegexConfigOrStr
    """The guardrail action to configure when matching regular expression is detected."""

    input_action: Optional[InputActionGuardrailRegexConfigOrStr] = Field(default=UNSET, alias="inputAction")
    """Specifies the action to take when harmful content is detected in the input. Supported values include: BLOCK –
    Block the content and replace it with blocked messaging. NONE – Take no action but return detection information in
    the trace response."""

    output_action: Optional[OutputActionGuardrailRegexConfigOrStr] = Field(default=UNSET, alias="outputAction")
    """Specifies the action to take when harmful content is detected in the output. Supported values include: BLOCK –
    Block the content and replace it with blocked messaging. NONE – Take no action but return detection information in
    the trace response."""

    input_enabled: Optional[bool] = Field(default=UNSET, alias="inputEnabled")
    """Specifies whether to enable guardrail evaluation on the input. When disabled, you aren't charged for the
    evaluation. The evaluation doesn't appear in the response."""

    output_enabled: Optional[bool] = Field(default=UNSET, alias="outputEnabled")
    """Specifies whether to enable guardrail evaluation on the output. When disabled, you aren't charged for the
    evaluation. The evaluation doesn't appear in the response."""


class GuardrailRegexConfigDict(TypedDict):
    name: str
    description: NotRequired[str]
    pattern: str
    action: ActionGuardrailRegexConfigOrStr
    input_action: NotRequired[InputActionGuardrailRegexConfigOrStr]
    output_action: NotRequired[OutputActionGuardrailRegexConfigOrStr]
    input_enabled: NotRequired[bool]
    output_enabled: NotRequired[bool]
