from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .external_proxy import ExternalProxy, ExternalProxyDict


class Proxy(SdkBaseModel):
    """Exactly one member is set."""

    external_proxy: Optional[ExternalProxy] = Field(default=UNSET, alias="externalProxy")


class ProxyDict(TypedDict):
    external_proxy: NotRequired[ExternalProxyDict]
