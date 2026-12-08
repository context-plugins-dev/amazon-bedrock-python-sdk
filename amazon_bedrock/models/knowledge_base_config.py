from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .retrieve_and_generate_configuration import RetrieveAndGenerateConfiguration, RetrieveAndGenerateConfigurationDict
from .retrieve_config import RetrieveConfig, RetrieveConfigDict


class KnowledgeBaseConfig(SdkBaseModel):
    """Exactly one member is set."""

    retrieve_config: Optional[RetrieveConfig] = Field(default=UNSET, alias="retrieveConfig")
    retrieve_and_generate_config: Optional[RetrieveAndGenerateConfiguration] = Field(
        default=UNSET, alias="retrieveAndGenerateConfig"
    )


class KnowledgeBaseConfigDict(TypedDict):
    retrieve_config: NotRequired[RetrieveConfigDict]
    retrieve_and_generate_config: NotRequired[RetrieveAndGenerateConfigurationDict]
