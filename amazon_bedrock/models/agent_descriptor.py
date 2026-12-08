from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AgentDescriptor(SdkBaseModel):
    alias_arn: Optional[str] = Field(default=UNSET, alias="aliasArn")
    """The agent's alias ARN."""


class AgentDescriptorDict(TypedDict):
    alias_arn: NotRequired[str]
