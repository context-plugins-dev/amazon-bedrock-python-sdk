from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class S3VectorsConfiguration(SdkBaseModel):
    vector_bucket_arn: Optional[str] = Field(default=UNSET, alias="vectorBucketArn")
    """The Amazon Resource Name (ARN) of the S3 bucket where vector embeddings are stored. This bucket contains the
    vector data used by the knowledge base."""

    index_arn: Optional[str] = Field(default=UNSET, alias="indexArn")
    """The Amazon Resource Name (ARN) of the vector index used for the knowledge base. This ARN identifies the specific
    vector index resource within Amazon Bedrock."""

    index_name: Optional[str] = Field(default=UNSET, alias="indexName")
    """The name of the vector index used for the knowledge base. This name identifies the vector index within the Amazon
    Bedrock service."""


class S3VectorsConfigurationDict(TypedDict):
    vector_bucket_arn: NotRequired[str]
    index_arn: NotRequired[str]
    index_name: NotRequired[str]
