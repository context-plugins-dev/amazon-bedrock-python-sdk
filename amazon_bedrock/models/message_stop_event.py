from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.stop_reason import StopReasonOrStr


class MessageStopEvent(SdkBaseModel):
    stop_reason: StopReasonOrStr = Field(alias="stopReason")
    """The reason why the model stopped generating output."""

    additional_model_response_fields: Optional[dict[str, Any]] = Field(
        default=UNSET, alias="additionalModelResponseFields"
    )
    """The additional model response fields."""


class MessageStopEventDict(TypedDict):
    stop_reason: StopReasonOrStr
    additional_model_response_fields: NotRequired[dict[str, Any]]
