from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .output_format import OutputFormat, OutputFormatDict


class OutputConfig(SdkBaseModel):
    text_format: Optional[OutputFormat] = Field(default=UNSET, alias="textFormat")
    effort: Optional[str] = UNSET
    """The effort level for the model to use when generating a response. Higher effort levels allow the model to spend
    more time reasoning before responding. Supported values are low, medium, high, xhigh, and max. When extended
    thinking is disabled, the effort level is capped at high. Use effort high or below, or enable thinking to use higher
    effort levels."""


class OutputConfigDict(TypedDict):
    text_format: NotRequired[OutputFormatDict]
    effort: NotRequired[str]
