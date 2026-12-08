from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BlueprintsVersionsRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")


class BlueprintsVersionsRequestDict(TypedDict):
    client_token: NotRequired[str]
