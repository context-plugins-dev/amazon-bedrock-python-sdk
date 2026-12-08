from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .guardrail_image_block import GuardrailImageBlock, GuardrailImageBlockDict
from .guardrail_text_block import GuardrailTextBlock, GuardrailTextBlockDict


class GuardrailContentBlock(SdkBaseModel):
    """Exactly one member is set."""

    text: Optional[GuardrailTextBlock] = UNSET
    image: Optional[GuardrailImageBlock] = UNSET


class GuardrailContentBlockDict(TypedDict):
    text: NotRequired[GuardrailTextBlockDict]
    image: NotRequired[GuardrailImageBlockDict]
