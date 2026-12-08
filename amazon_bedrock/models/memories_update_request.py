from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .indexed_key import IndexedKey, IndexedKeyDict
from .modify_memory_strategies import ModifyMemoryStrategies, ModifyMemoryStrategiesDict
from .namespace_key_entry import NamespaceKeyEntry, NamespaceKeyEntryDict
from .stream_delivery_resources import StreamDeliveryResources, StreamDeliveryResourcesDict


class MemoriesUpdateRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A client token is used for keeping track of idempotent requests. It can contain a session id which can be around
    250 chars, combined with a unique Amazon Web Services identifier."""

    description: Optional[str] = UNSET
    """The updated description of the AgentCore Memory resource."""

    event_expiry_duration: Optional[int] = Field(default=UNSET, alias="eventExpiryDuration")
    """The number of days after which memory events expire, between 7 and 3650 days."""

    memory_execution_role_arn: Optional[str] = Field(default=UNSET, alias="memoryExecutionRoleArn")
    """The ARN of the IAM role that provides permissions for the AgentCore Memory resource."""

    memory_strategies: Optional[ModifyMemoryStrategies] = Field(default=UNSET, alias="memoryStrategies")
    add_indexed_keys: Optional[list[IndexedKey]] = Field(default=UNSET, alias="addIndexedKeys")
    """Additional metadata keys to index. Previously indexed keys cannot be removed."""

    namespace_keys: Optional[list[NamespaceKeyEntry]] = Field(default=UNSET, alias="namespaceKeys")
    """The namespace variable key definitions with validation rules for this memory. This value fully replaces the
    existing set — any key you omit is removed. Any referenced namespaceKey omission will throw ValidationException."""

    stream_delivery_resources: Optional[StreamDeliveryResources] = Field(default=UNSET, alias="streamDeliveryResources")


class MemoriesUpdateRequestDict(TypedDict):
    client_token: NotRequired[str]
    description: NotRequired[str]
    event_expiry_duration: NotRequired[int]
    memory_execution_role_arn: NotRequired[str]
    memory_strategies: NotRequired[ModifyMemoryStrategiesDict]
    add_indexed_keys: NotRequired[list[IndexedKeyDict]]
    namespace_keys: NotRequired[list[NamespaceKeyEntryDict]]
    stream_delivery_resources: NotRequired[StreamDeliveryResourcesDict]
