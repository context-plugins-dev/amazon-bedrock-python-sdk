from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.input_action_variant_fqjxns import InputActionVariantFqjxnsOrStr
from .enums.output_action_variant_xgedal import OutputActionVariantXgedalOrStr


class GuardrailTopicConfig(SdkBaseModel):
    name: str
    """The name of the topic to deny."""

    definition: str
    """A definition of the topic to deny."""

    examples: Optional[list[str]] = UNSET
    """A list of prompts, each of which is an example of a prompt that can be categorized as belonging to the topic."""

    type_: Literal["DENY"] = Field(default="DENY", alias="type")
    """Specifies to deny the topic."""

    input_action: Optional[InputActionVariantFqjxnsOrStr] = Field(default=UNSET, alias="inputAction")
    """Specifies the action to take when harmful content is detected in the input. Supported values include: BLOCK –
    Block the content and replace it with blocked messaging. NONE – Take no action but return detection information in
    the trace response."""

    output_action: Optional[OutputActionVariantXgedalOrStr] = Field(default=UNSET, alias="outputAction")
    """Specifies the action to take when harmful content is detected in the output. Supported values include: BLOCK –
    Block the content and replace it with blocked messaging. NONE – Take no action but return detection information in
    the trace response."""

    input_enabled: Optional[bool] = Field(default=UNSET, alias="inputEnabled")
    """Specifies whether to enable guardrail evaluation on the input. When disabled, you aren't charged for the
    evaluation. The evaluation doesn't appear in the response."""

    output_enabled: Optional[bool] = Field(default=UNSET, alias="outputEnabled")
    """Specifies whether to enable guardrail evaluation on the output. When disabled, you aren't charged for the
    evaluation. The evaluation doesn't appear in the response."""


class GuardrailTopicConfigDict(TypedDict):
    name: str
    definition: str
    examples: NotRequired[list[str]]
    type_: Literal["DENY"]
    input_action: NotRequired[InputActionVariantFqjxnsOrStr]
    output_action: NotRequired[OutputActionVariantXgedalOrStr]
    input_enabled: NotRequired[bool]
    output_enabled: NotRequired[bool]
