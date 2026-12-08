from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TargetRef(SdkBaseModel):
    name: str
    """The name of the gateway target."""


class TargetRefDict(TypedDict):
    name: str
