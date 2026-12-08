from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RuntimesStopruntimesessionRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """Idempotent token used to identify the request. If you use the same token with multiple requests, the same
    response is returned. Use ClientToken to prevent the same request from being processed more than once."""


class RuntimesStopruntimesessionRequestDict(TypedDict):
    client_token: NotRequired[str]
