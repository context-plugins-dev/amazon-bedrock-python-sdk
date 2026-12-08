from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GatewayFilter(SdkBaseModel):
    target_paths: Optional[list[str]] = Field(default=UNSET, alias="targetPaths")
    """A list of target path patterns to include in the A/B test."""


class GatewayFilterDict(TypedDict):
    target_paths: NotRequired[list[str]]
