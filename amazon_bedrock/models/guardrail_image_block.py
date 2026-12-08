from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.format_guardrail_image_block import FormatGuardrailImageBlockOrStr
from .guardrail_image_source import GuardrailImageSource, GuardrailImageSourceDict


class GuardrailImageBlock(SdkBaseModel):
    format: FormatGuardrailImageBlockOrStr
    """The format details for the file type of the image blocked by the guardrail."""

    source: GuardrailImageSource
    """Exactly one member is set."""


class GuardrailImageBlockDict(TypedDict):
    format: FormatGuardrailImageBlockOrStr
    source: GuardrailImageSourceDict
