from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type_amazon_bedrock_evaluation_jobs_api import TypeAmazonBedrockEvaluationJobsApiOrStr


class MetadataAttributeSchema(SdkBaseModel):
    key: str
    """The unique identifier for the metadata attribute. This key is used to reference the attribute in filter
    expressions and reranking configurations."""

    type_: TypeAmazonBedrockEvaluationJobsApiOrStr = Field(alias="type")
    """The data type of the metadata attribute. The type determines how the attribute can be used in filter expressions
    and reranking."""

    description: str
    """An optional description of the metadata attribute that provides additional context about its purpose and
    usage."""


class MetadataAttributeSchemaDict(TypedDict):
    key: str
    type_: TypeAmazonBedrockEvaluationJobsApiOrStr
    description: str
