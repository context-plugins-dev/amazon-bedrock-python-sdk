from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SystemTool(SdkBaseModel):
    name: str
    """The name of the system-defined tool that you want to call."""


class SystemToolDict(TypedDict):
    name: str
