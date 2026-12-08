from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_retrieve_and_generate_configuration import TypeRetrieveAndGenerateConfigurationOrStr
from .external_sources_retrieve_and_generate_configuration import (
    ExternalSourcesRetrieveAndGenerateConfiguration,
    ExternalSourcesRetrieveAndGenerateConfigurationDict,
)
from .knowledge_base_retrieve_and_generate_configuration import (
    KnowledgeBaseRetrieveAndGenerateConfiguration,
    KnowledgeBaseRetrieveAndGenerateConfigurationDict,
)


class RetrieveAndGenerateConfiguration(SdkBaseModel):
    type_: TypeRetrieveAndGenerateConfigurationOrStr = Field(alias="type")
    """The type of resource that contains your data for retrieving information and generating responses. If you choose
    to use EXTERNAL_SOURCES, then currently only Claude 3 Sonnet models for knowledge bases are supported."""

    knowledge_base_configuration: Optional[KnowledgeBaseRetrieveAndGenerateConfiguration] = Field(
        default=UNSET, alias="knowledgeBaseConfiguration"
    )
    external_sources_configuration: Optional[ExternalSourcesRetrieveAndGenerateConfiguration] = Field(
        default=UNSET, alias="externalSourcesConfiguration"
    )


class RetrieveAndGenerateConfigurationDict(TypedDict):
    type_: TypeRetrieveAndGenerateConfigurationOrStr
    knowledge_base_configuration: NotRequired[KnowledgeBaseRetrieveAndGenerateConfigurationDict]
    external_sources_configuration: NotRequired[ExternalSourcesRetrieveAndGenerateConfigurationDict]
