from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .indexed_key import IndexedKey, IndexedKeyDict
from .memory_strategy_input import MemoryStrategyInput, MemoryStrategyInputDict
from .namespace_key_entry import NamespaceKeyEntry, NamespaceKeyEntryDict
from .stream_delivery_resources import StreamDeliveryResources, StreamDeliveryResourcesDict


class MemoriesCreateRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token
    matches a previous request, Amazon Bedrock ignores the request but does not return an error."""

    name: str
    """The name of the memory. The name must be unique within your account."""

    description: Optional[str] = UNSET
    """The description of the memory."""

    encryption_key_arn: Optional[str] = Field(default=UNSET, alias="encryptionKeyArn")
    """The Amazon Resource Name (ARN) of the KMS key used to encrypt the memory data."""

    memory_execution_role_arn: Optional[str] = Field(default=UNSET, alias="memoryExecutionRoleArn")
    """The Amazon Resource Name (ARN) of the IAM role that provides permissions for the memory to access Amazon Web
    Services services."""

    event_expiry_duration: int = Field(alias="eventExpiryDuration")
    """The number of days after which memory events expire, between 7 and 3650 days."""

    memory_strategies: Optional[list[MemoryStrategyInput]] = Field(default=UNSET, alias="memoryStrategies")
    """The memory strategies to use for this memory. Strategies define how information is extracted, processed, and
    consolidated."""

    indexed_keys: Optional[list[IndexedKey]] = Field(default=UNSET, alias="indexedKeys")
    """Metadata keys to index for filtering. Once declared, indexed keys cannot be removed."""

    namespace_keys: Optional[list[NamespaceKeyEntry]] = Field(default=UNSET, alias="namespaceKeys")
    """The namespace variable key definitions with optional validation rules. Use these namespaceKeys in
    namespaceTemplates to control namespace hierarchy."""

    stream_delivery_resources: Optional[StreamDeliveryResources] = Field(default=UNSET, alias="streamDeliveryResources")
    tags: Optional[dict[str, str]] = UNSET
    """A map of tag keys and values to assign to an AgentCore Memory. Tags enable you to categorize your resources in
    different ways, for example, by purpose, owner, or environment."""


class MemoriesCreateRequestDict(TypedDict):
    client_token: NotRequired[str]
    name: str
    description: NotRequired[str]
    encryption_key_arn: NotRequired[str]
    memory_execution_role_arn: NotRequired[str]
    event_expiry_duration: int
    memory_strategies: NotRequired[list[MemoryStrategyInputDict]]
    indexed_keys: NotRequired[list[IndexedKeyDict]]
    namespace_keys: NotRequired[list[NamespaceKeyEntryDict]]
    stream_delivery_resources: NotRequired[StreamDeliveryResourcesDict]
    tags: NotRequired[dict[str, str]]
