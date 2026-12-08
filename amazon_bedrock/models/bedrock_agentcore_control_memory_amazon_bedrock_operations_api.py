from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_bedrock_agentcore_control_memory import StatusBedrockAgentcoreControlMemoryOrStr
from .indexed_key import IndexedKey, IndexedKeyDict
from .memory_strategy import MemoryStrategy, MemoryStrategyDict
from .namespace_key_entry import NamespaceKeyEntry, NamespaceKeyEntryDict
from .stream_delivery_resources import StreamDeliveryResources, StreamDeliveryResourcesDict


class BedrockAgentcoreControlMemoryAmazonBedrockOperationsApi(SdkBaseModel):
    arn: str
    """The Amazon Resource Name (ARN) of the memory."""

    id: str
    """The unique identifier of the memory."""

    name: str
    """The name of the memory."""

    description: Optional[str] = UNSET
    """The description of the memory."""

    encryption_key_arn: Optional[str] = Field(default=UNSET, alias="encryptionKeyArn")
    """The ARN of the KMS key used to encrypt the memory."""

    memory_execution_role_arn: Optional[str] = Field(default=UNSET, alias="memoryExecutionRoleArn")
    """The ARN of the IAM role that provides permissions for the memory."""

    event_expiry_duration: int = Field(alias="eventExpiryDuration")
    """The number of days after which memory events will expire."""

    status: StatusBedrockAgentcoreControlMemoryOrStr
    """The current status of the memory."""

    failure_reason: Optional[str] = Field(default=UNSET, alias="failureReason")
    """The reason for failure if the memory is in a failed state."""

    created_at: str = Field(alias="createdAt")
    """The timestamp when the memory was created."""

    updated_at: str = Field(alias="updatedAt")
    """The timestamp when the memory was last updated."""

    strategies: Optional[list[MemoryStrategy]] = UNSET
    """The list of memory strategies associated with this memory."""

    indexed_keys: Optional[list[IndexedKey]] = Field(default=UNSET, alias="indexedKeys")
    """The indexed metadata keys for this memory. Only indexed keys can be used in metadata filters."""

    namespace_keys: Optional[list[NamespaceKeyEntry]] = Field(default=UNSET, alias="namespaceKeys")
    """The namespace variable key definitions for this memory. Namespace keys define custom variables used in
    namespaceTemplates with optional validation rules."""

    stream_delivery_resources: Optional[StreamDeliveryResources] = Field(default=UNSET, alias="streamDeliveryResources")
    managed_by_resource_arn: Optional[str] = Field(default=UNSET, alias="managedByResourceArn")
    """ARN of the resource managing this memory (e.g. a harness). When set, strategy modifications and deletion are only
    allowed through the managing resource."""


class BedrockAgentcoreControlMemoryAmazonBedrockOperationsApiDict(TypedDict):
    arn: str
    id: str
    name: str
    description: NotRequired[str]
    encryption_key_arn: NotRequired[str]
    memory_execution_role_arn: NotRequired[str]
    event_expiry_duration: int
    status: StatusBedrockAgentcoreControlMemoryOrStr
    failure_reason: NotRequired[str]
    created_at: str
    updated_at: str
    strategies: NotRequired[list[MemoryStrategyDict]]
    indexed_keys: NotRequired[list[IndexedKeyDict]]
    namespace_keys: NotRequired[list[NamespaceKeyEntryDict]]
    stream_delivery_resources: NotRequired[StreamDeliveryResourcesDict]
    managed_by_resource_arn: NotRequired[str]
