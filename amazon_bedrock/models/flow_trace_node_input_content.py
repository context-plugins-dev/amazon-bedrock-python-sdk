from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FlowTraceNodeInputContent(SdkBaseModel):
    """Exactly one member is set."""

    document: Optional[dict[str, Any]] = UNSET
    """The content of the node input."""


class FlowTraceNodeInputContentDict(TypedDict):
    document: NotRequired[dict[str, Any]]
