from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .agentic_retrieve_configuration import AgenticRetrieveConfiguration, AgenticRetrieveConfigurationDict
from .agentic_retrieve_instruction_configuration import (
    AgenticRetrieveInstructionConfiguration,
    AgenticRetrieveInstructionConfigurationDict,
)
from .agentic_retrieve_memory_configuration import (
    AgenticRetrieveMemoryConfiguration,
    AgenticRetrieveMemoryConfigurationDict,
)
from .agentic_retrieve_message import AgenticRetrieveMessage, AgenticRetrieveMessageDict
from .agentic_retrieve_policy_configuration import (
    AgenticRetrievePolicyConfiguration,
    AgenticRetrievePolicyConfigurationDict,
)
from .agentic_retriever import AgenticRetriever, AgenticRetrieverDict
from .user_context import UserContext, UserContextDict


class AgenticRetrieveStreamRequest(SdkBaseModel):
    messages: list[AgenticRetrieveMessage]
    """The list of messages for the agentic retrieval conversation."""

    retrievers: list[AgenticRetriever]
    """The list of retrievers to use for agentic retrieval."""

    agentic_retrieve_configuration: AgenticRetrieveConfiguration = Field(alias="agenticRetrieveConfiguration")
    policy_configuration: Optional[AgenticRetrievePolicyConfiguration] = Field(
        default=UNSET, alias="policyConfiguration"
    )
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Opaque continuation token for paginated results."""

    user_context: Optional[UserContext] = Field(default=UNSET, alias="userContext")
    memory_configuration: Optional[AgenticRetrieveMemoryConfiguration] = Field(
        default=UNSET, alias="memoryConfiguration"
    )
    retrieval_instruction_configuration: Optional[AgenticRetrieveInstructionConfiguration] = Field(
        default=UNSET, alias="retrievalInstructionConfiguration"
    )
    generate_response: Optional[bool] = Field(default=UNSET, alias="generateResponse")
    """Whether to generate a response based on the retrieved results."""


class AgenticRetrieveStreamRequestDict(TypedDict):
    messages: list[AgenticRetrieveMessageDict]
    retrievers: list[AgenticRetrieverDict]
    agentic_retrieve_configuration: AgenticRetrieveConfigurationDict
    policy_configuration: NotRequired[AgenticRetrievePolicyConfigurationDict]
    next_token: NotRequired[str]
    user_context: NotRequired[UserContextDict]
    memory_configuration: NotRequired[AgenticRetrieveMemoryConfigurationDict]
    retrieval_instruction_configuration: NotRequired[AgenticRetrieveInstructionConfigurationDict]
    generate_response: NotRequired[bool]
