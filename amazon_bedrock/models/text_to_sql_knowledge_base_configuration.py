from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TextToSqlKnowledgeBaseConfiguration(SdkBaseModel):
    knowledge_base_arn: str = Field(alias="knowledgeBaseArn")
    """The ARN of the knowledge base"""


class TextToSqlKnowledgeBaseConfigurationDict(TypedDict):
    knowledge_base_arn: str
