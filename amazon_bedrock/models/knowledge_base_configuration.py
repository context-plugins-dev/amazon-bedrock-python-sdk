from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_amazon_bedrock_knowledge_bases_api import TypeAmazonBedrockKnowledgeBasesApiOrStr
from .kendra_knowledge_base_configuration import KendraKnowledgeBaseConfiguration, KendraKnowledgeBaseConfigurationDict
from .managed_knowledge_base_configuration import (
    ManagedKnowledgeBaseConfiguration,
    ManagedKnowledgeBaseConfigurationDict,
)
from .sql_knowledge_base_configuration import SqlKnowledgeBaseConfiguration, SqlKnowledgeBaseConfigurationDict
from .vector_knowledge_base_configuration import VectorKnowledgeBaseConfiguration, VectorKnowledgeBaseConfigurationDict


class KnowledgeBaseConfiguration(SdkBaseModel):
    type_: TypeAmazonBedrockKnowledgeBasesApiOrStr = Field(alias="type")
    """The type of data that the data source is converted into for the knowledge base. Choose MANAGED to create a
    managed knowledge base."""

    vector_knowledge_base_configuration: Optional[VectorKnowledgeBaseConfiguration] = Field(
        default=UNSET, alias="vectorKnowledgeBaseConfiguration"
    )
    managed_knowledge_base_configuration: Optional[ManagedKnowledgeBaseConfiguration] = Field(
        default=UNSET, alias="managedKnowledgeBaseConfiguration"
    )
    kendra_knowledge_base_configuration: Optional[KendraKnowledgeBaseConfiguration] = Field(
        default=UNSET, alias="kendraKnowledgeBaseConfiguration"
    )
    sql_knowledge_base_configuration: Optional[SqlKnowledgeBaseConfiguration] = Field(
        default=UNSET, alias="sqlKnowledgeBaseConfiguration"
    )


class KnowledgeBaseConfigurationDict(TypedDict):
    type_: TypeAmazonBedrockKnowledgeBasesApiOrStr
    vector_knowledge_base_configuration: NotRequired[VectorKnowledgeBaseConfigurationDict]
    managed_knowledge_base_configuration: NotRequired[ManagedKnowledgeBaseConfigurationDict]
    kendra_knowledge_base_configuration: NotRequired[KendraKnowledgeBaseConfigurationDict]
    sql_knowledge_base_configuration: NotRequired[SqlKnowledgeBaseConfigurationDict]
