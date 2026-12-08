from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RequestBodyModel(SdkBaseModel):
    content: Optional[dict[str, Any]] = UNSET
    """The content in the request body."""


class RequestBodyModelDict(TypedDict):
    content: NotRequired[dict[str, Any]]
