from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .fallback import Fallback, FallbackDict


class TargetTrafficSplitEntry(SdkBaseModel):
    target_name: str = Field(alias="targetName")
    """The name of the target to route traffic to."""

    model: Optional[str] = UNSET
    """The model ID to send to the target for this variant. Supported only for inference targets. If you don't specify a
    model, the gateway sends the model from the original request."""

    fallback: Optional[Fallback] = UNSET
    name: str
    """The name of this traffic split variant."""

    weight: int
    """The percentage of traffic to route to this variant."""

    description: Optional[str] = UNSET
    """The description of this traffic split variant."""

    metadata: Optional[dict[str, str]] = UNSET
    """Key-value metadata associated with this traffic split variant."""


class TargetTrafficSplitEntryDict(TypedDict):
    target_name: str
    model: NotRequired[str]
    fallback: NotRequired[FallbackDict]
    name: str
    weight: int
    description: NotRequired[str]
    metadata: NotRequired[dict[str, str]]
