from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GatewaysSynchronizeTargetsRequest(SdkBaseModel):
    target_id_list: list[str] = Field(alias="targetIdList")
    """The target ID list."""


class GatewaysSynchronizeTargetsRequestDict(TypedDict):
    target_id_list: list[str]
