from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class KendraKnowledgeBaseConfiguration(SdkBaseModel):
    kendra_index_arn: str = Field(alias="kendraIndexArn")
    """The ARN of the Amazon Kendra index."""


class KendraKnowledgeBaseConfigurationDict(TypedDict):
    kendra_index_arn: str
