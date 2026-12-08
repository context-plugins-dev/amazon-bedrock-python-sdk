from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GuardrailImageSource(SdkBaseModel):
    """Exactly one member is set."""

    bytes_: Optional[str] = Field(default=UNSET, alias="bytes")
    """The bytes details of the guardrail image source. Object used in independent api."""


class GuardrailImageSourceDict(TypedDict):
    bytes_: NotRequired[str]
