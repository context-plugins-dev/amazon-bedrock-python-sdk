from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .agentic_retrieve_memory_retrieval_config import (
    AgenticRetrieveMemoryRetrievalConfig,
    AgenticRetrieveMemoryRetrievalConfigDict,
)
from .agentic_retrieve_memory_session_binding import (
    AgenticRetrieveMemorySessionBinding,
    AgenticRetrieveMemorySessionBindingDict,
)
from .enums.persistence_mode import PersistenceModeOrStr


class AgenticRetrieveMemoryConfiguration(SdkBaseModel):
    memory_id: str = Field(alias="memoryId")
    """The identifier of the AgentCore Memory resource to use. The resource must exist in your account and be in the
    ACTIVE state."""

    session_binding: Optional[AgenticRetrieveMemorySessionBinding] = Field(default=UNSET, alias="sessionBinding")
    retrieval_configs: Optional[list[AgenticRetrieveMemoryRetrievalConfig]] = Field(
        default=UNSET, alias="retrievalConfigs"
    )
    """Specifies the long-term memory configuration the agent can retrieve from. The agent decides whether to retrieve
    and composes its own query. This field currently accepts at most one entry."""

    persistence_mode: Optional[PersistenceModeOrStr] = Field(default=UNSET, alias="persistenceMode")
    """Specifies whether the agent-generated answer is written back to the given short-term memory session, and applies
    only when sessionBinding is set. Valid values: DEFAULT (default) – Specifies that the question and the
    agent-generated answer are persisted to the session as a single event. This value requires generateResponse to be
    true. NONE – Specifies that the session is left unchanged."""


class AgenticRetrieveMemoryConfigurationDict(TypedDict):
    memory_id: str
    session_binding: NotRequired[AgenticRetrieveMemorySessionBindingDict]
    retrieval_configs: NotRequired[list[AgenticRetrieveMemoryRetrievalConfigDict]]
    persistence_mode: NotRequired[PersistenceModeOrStr]
