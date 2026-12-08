from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .agentic_retrieve_message_content import AgenticRetrieveMessageContent, AgenticRetrieveMessageContentDict


class AgenticRetrieveMemoryRetrieveDetails(SdkBaseModel):
    input_query: AgenticRetrieveMessageContent = Field(alias="inputQuery")
    memory_id: str = Field(alias="memoryId")
    """The identifier of the AgentCore Memory resource retrieved from."""

    namespace: Optional[str] = UNSET
    """The namespace prefix retrieved from, as supplied in the request. This field is present when the request specified
    namespace."""

    namespace_path: Optional[str] = Field(default=UNSET, alias="namespacePath")
    """The parent namespace retrieved from hierarchically, as supplied in the request. This field is present when the
    request specified namespacePath."""

    strategy_id: Optional[str] = Field(default=UNSET, alias="strategyId")
    """The extraction strategy that restricted retrieval, if the request specified one."""


class AgenticRetrieveMemoryRetrieveDetailsDict(TypedDict):
    input_query: AgenticRetrieveMessageContentDict
    memory_id: str
    namespace: NotRequired[str]
    namespace_path: NotRequired[str]
    strategy_id: NotRequired[str]
