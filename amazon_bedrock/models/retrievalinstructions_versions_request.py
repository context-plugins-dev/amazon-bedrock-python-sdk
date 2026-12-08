from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RetrievalinstructionsVersionsRequest(SdkBaseModel):
    description: Optional[str] = UNSET
    """A description of this version. Independent of the retrieval instruction's own description."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A caller-supplied token that makes a retried call return the version created by the first call rather than a
    second version. The window is 8 hours."""


class RetrievalinstructionsVersionsRequestDict(TypedDict):
    description: NotRequired[str]
    client_token: NotRequired[str]
