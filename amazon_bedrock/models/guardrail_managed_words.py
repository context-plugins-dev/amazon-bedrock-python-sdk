from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.input_action import InputActionOrStr
from .enums.output_action import OutputActionOrStr


class GuardrailManagedWords(SdkBaseModel):
    type_: Literal["PROFANITY"] = Field(default="PROFANITY", alias="type")
    """ManagedWords$type The managed word type that was configured for the guardrail. (For now, we only offer profanity
    word list)"""

    input_action: Optional[InputActionOrStr] = Field(default=UNSET, alias="inputAction")
    """The action to take when harmful content is detected in the input. Supported values include: BLOCK – Block the
    content and replace it with blocked messaging. NONE – Take no action but return detection information in the trace
    response."""

    output_action: Optional[OutputActionOrStr] = Field(default=UNSET, alias="outputAction")
    """The action to take when harmful content is detected in the output. Supported values include: BLOCK – Block the
    content and replace it with blocked messaging. NONE – Take no action but return detection information in the trace
    response."""

    input_enabled: Optional[bool] = Field(default=UNSET, alias="inputEnabled")
    """Indicates whether guardrail evaluation is enabled on the input. When disabled, you aren't charged for the
    evaluation. The evaluation doesn't appear in the response."""

    output_enabled: Optional[bool] = Field(default=UNSET, alias="outputEnabled")
    """Indicates whether guardrail evaluation is enabled on the output. When disabled, you aren't charged for the
    evaluation. The evaluation doesn't appear in the response."""


class GuardrailManagedWordsDict(TypedDict):
    type_: Literal["PROFANITY"]
    input_action: NotRequired[InputActionOrStr]
    output_action: NotRequired[OutputActionOrStr]
    input_enabled: NotRequired[bool]
    output_enabled: NotRequired[bool]
