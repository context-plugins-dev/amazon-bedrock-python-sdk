from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.format_guardrail_converse_image_block import FormatGuardrailConverseImageBlockOrStr
from .guardrail_converse_image_source import GuardrailConverseImageSource, GuardrailConverseImageSourceDict


class GuardrailConverseImageBlock(SdkBaseModel):
    format: FormatGuardrailConverseImageBlockOrStr
    """The format details for the image type of the guardrail converse image block."""

    source: GuardrailConverseImageSource
    """Exactly one member is set."""


class GuardrailConverseImageBlockDict(TypedDict):
    format: FormatGuardrailConverseImageBlockOrStr
    source: GuardrailConverseImageSourceDict
