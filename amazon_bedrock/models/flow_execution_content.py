from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FlowExecutionContent(SdkBaseModel):
    """Exactly one member is set."""

    document: Optional[dict[str, Any]] = UNSET
    """The document content of the field, which can contain text or structured data."""


class FlowExecutionContentDict(TypedDict):
    document: NotRequired[dict[str, Any]]
