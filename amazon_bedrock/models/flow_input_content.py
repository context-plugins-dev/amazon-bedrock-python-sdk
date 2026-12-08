from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FlowInputContent(SdkBaseModel):
    """Exactly one member is set."""

    document: Optional[dict[str, Any]] = UNSET
    """The input to send to the prompt flow input node."""


class FlowInputContentDict(TypedDict):
    document: NotRequired[dict[str, Any]]
