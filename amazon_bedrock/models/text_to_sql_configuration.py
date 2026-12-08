from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .text_to_sql_knowledge_base_configuration import (
    TextToSqlKnowledgeBaseConfiguration,
    TextToSqlKnowledgeBaseConfigurationDict,
)


class TextToSqlConfiguration(SdkBaseModel):
    type_: Literal["KNOWLEDGE_BASE"] = Field(default="KNOWLEDGE_BASE", alias="type")
    """The type of resource to use in transformation."""

    knowledge_base_configuration: Optional[TextToSqlKnowledgeBaseConfiguration] = Field(
        default=UNSET, alias="knowledgeBaseConfiguration"
    )


class TextToSqlConfigurationDict(TypedDict):
    type_: Literal["KNOWLEDGE_BASE"]
    knowledge_base_configuration: NotRequired[TextToSqlKnowledgeBaseConfigurationDict]
