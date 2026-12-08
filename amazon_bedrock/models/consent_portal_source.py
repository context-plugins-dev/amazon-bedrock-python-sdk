from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ConsentPortalSource(SdkBaseModel):
    identifier: str
    """The identifier of the source resource. For an agentcore-gateway source, this is the gateway ID or its Amazon
    Resource Name (ARN)."""

    type_: Literal["agentcore-gateway"] = Field(default="agentcore-gateway", alias="type")
    """The type of the source resource."""


class ConsentPortalSourceDict(TypedDict):
    identifier: str
    type_: Literal["agentcore-gateway"]
