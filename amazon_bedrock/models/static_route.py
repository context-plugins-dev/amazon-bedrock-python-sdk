from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .fallback import Fallback, FallbackDict


class StaticRoute(SdkBaseModel):
    target_name: str = Field(alias="targetName")
    """The name of the target to route requests to."""

    model: Optional[str] = UNSET
    """The model ID to send to the target. Supported only for inference targets. If you don't specify a model, the
    gateway sends the model from the original request."""

    fallback: Optional[Fallback] = UNSET


class StaticRouteDict(TypedDict):
    target_name: str
    model: NotRequired[str]
    fallback: NotRequired[FallbackDict]
