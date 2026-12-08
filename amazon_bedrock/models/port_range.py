from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PortRange(SdkBaseModel):
    from_: int = Field(alias="from")
    """The first port in the inclusive range."""

    to: int
    """The last port in the inclusive range."""


class PortRangeDict(TypedDict):
    from_: int
    to: int
