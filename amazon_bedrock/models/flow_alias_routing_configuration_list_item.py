from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FlowAliasRoutingConfigurationListItem(SdkBaseModel):
    flow_version: Optional[str] = Field(default=UNSET, alias="flowVersion")
    """The version that the alias maps to."""


class FlowAliasRoutingConfigurationListItemDict(TypedDict):
    flow_version: NotRequired[str]
