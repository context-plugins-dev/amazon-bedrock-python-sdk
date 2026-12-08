from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FlowMultiTurnInputContent(SdkBaseModel):
    """Exactly one member is set."""

    document: Optional[dict[str, Any]] = UNSET
    """The requested additional input to send back to the multi-turn flow node."""


class FlowMultiTurnInputContentDict(TypedDict):
    document: NotRequired[dict[str, Any]]
