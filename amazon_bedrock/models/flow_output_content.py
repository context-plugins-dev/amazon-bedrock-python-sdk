from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FlowOutputContent(SdkBaseModel):
    """Exactly one member is set."""

    document: Optional[dict[str, Any]] = UNSET
    """The content in the output."""


class FlowOutputContentDict(TypedDict):
    document: NotRequired[dict[str, Any]]
