from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .basic_auth import BasicAuth, BasicAuthDict


class ProxyCredentials(SdkBaseModel):
    """Exactly one member is set."""

    basic_auth: Optional[BasicAuth] = Field(default=UNSET, alias="basicAuth")


class ProxyCredentialsDict(TypedDict):
    basic_auth: NotRequired[BasicAuthDict]
