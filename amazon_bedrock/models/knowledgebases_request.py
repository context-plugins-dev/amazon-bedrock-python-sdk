from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .knowledge_base_configuration import KnowledgeBaseConfiguration, KnowledgeBaseConfigurationDict
from .storage_configuration import StorageConfiguration, StorageConfigurationDict


class KnowledgebasesRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token
    matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information,
    see Ensuring idempotency."""

    name: str
    """A name for the knowledge base."""

    description: Optional[str] = UNSET
    """A description of the knowledge base."""

    role_arn: str = Field(alias="roleArn")
    """The Amazon Resource Name (ARN) of the IAM role with permissions to invoke API operations on the knowledge
    base."""

    knowledge_base_configuration: KnowledgeBaseConfiguration = Field(alias="knowledgeBaseConfiguration")
    storage_configuration: Optional[StorageConfiguration] = Field(default=UNSET, alias="storageConfiguration")
    tags: Optional[dict[str, str]] = UNSET
    """Specify the key-value pairs for the tags that you want to attach to your knowledge base in this object."""


class KnowledgebasesRequestDict(TypedDict):
    client_token: NotRequired[str]
    name: str
    description: NotRequired[str]
    role_arn: str
    knowledge_base_configuration: KnowledgeBaseConfigurationDict
    storage_configuration: NotRequired[StorageConfigurationDict]
    tags: NotRequired[dict[str, str]]
