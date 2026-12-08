from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InferenceProfileModelSource(SdkBaseModel):
    """Exactly one member is set."""

    copy_from: Optional[str] = Field(default=UNSET, alias="copyFrom")
    """The ARN of the model or system-defined inference profile that is the source for the inference profile."""


class InferenceProfileModelSourceDict(TypedDict):
    copy_from: NotRequired[str]
