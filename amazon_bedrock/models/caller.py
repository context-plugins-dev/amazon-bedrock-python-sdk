from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Caller(SdkBaseModel):
    """Exactly one member is set."""

    agent_alias_arn: Optional[str] = Field(default=UNSET, alias="agentAliasArn")
    """The caller's agent alias ARN."""


class CallerDict(TypedDict):
    agent_alias_arn: NotRequired[str]
