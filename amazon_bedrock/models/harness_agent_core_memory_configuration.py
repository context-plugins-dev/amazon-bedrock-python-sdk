from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .harness_agent_core_memory_retrieval_config import (
    HarnessAgentCoreMemoryRetrievalConfig,
    HarnessAgentCoreMemoryRetrievalConfigDict,
)


class HarnessAgentCoreMemoryConfiguration(SdkBaseModel):
    arn: str
    """The ARN of the AgentCore Memory resource."""

    actor_id: Optional[str] = Field(default=UNSET, alias="actorId")
    """The actor ID for memory operations."""

    messages_count: Optional[int] = Field(default=UNSET, alias="messagesCount")
    """The number of messages to retrieve from memory."""

    retrieval_config: Optional[dict[str, HarnessAgentCoreMemoryRetrievalConfig]] = Field(
        default=UNSET, alias="retrievalConfig"
    )
    """The retrieval configuration for long-term memory, mapping namespace path templates to retrieval settings."""


class HarnessAgentCoreMemoryConfigurationDict(TypedDict):
    arn: str
    actor_id: NotRequired[str]
    messages_count: NotRequired[int]
    retrieval_config: NotRequired[dict[str, HarnessAgentCoreMemoryRetrievalConfigDict]]
