from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.agent_alias_status_variant_zxoumc import AgentAliasStatusVariantZxoumcOrStr


class DeleteAgentAliasResponse(SdkBaseModel):
    agent_id: str = Field(alias="agentId")
    """The unique identifier of the agent that the alias belongs to."""

    agent_alias_id: str = Field(alias="agentAliasId")
    """The unique identifier of the alias that was deleted."""

    agent_alias_status: AgentAliasStatusVariantZxoumcOrStr = Field(alias="agentAliasStatus")
    """The status of the alias."""


class DeleteAgentAliasResponseDict(TypedDict):
    agent_id: str
    agent_alias_id: str
    agent_alias_status: AgentAliasStatusVariantZxoumcOrStr
