from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .guardrail_converse_image_block import GuardrailConverseImageBlock, GuardrailConverseImageBlockDict
from .guardrail_converse_text_block import GuardrailConverseTextBlock, GuardrailConverseTextBlockDict


class GuardrailConverseContentBlock(SdkBaseModel):
    """Exactly one member is set."""

    text: Optional[GuardrailConverseTextBlock] = UNSET
    image: Optional[GuardrailConverseImageBlock] = UNSET


class GuardrailConverseContentBlockDict(TypedDict):
    text: NotRequired[GuardrailConverseTextBlockDict]
    image: NotRequired[GuardrailConverseImageBlockDict]
