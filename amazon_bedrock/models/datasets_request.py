from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_source_type import DataSourceType, DataSourceTypeDict
from .enums.schema_type_datasets_request import SchemaTypeDatasetsRequestOrStr


class DatasetsRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If you don't
    specify this field, a value is randomly generated for you. If this token matches a previous request, the service
    ignores the request, but doesn't return an error. For more information, see Ensuring idempotency."""

    dataset_name: str = Field(alias="datasetName")
    """Human-readable name for the dataset. Must be unique within the account. Immutable after creation."""

    description: Optional[str] = UNSET
    """A description of the dataset."""

    source: DataSourceType
    """Exactly one member is set."""

    schema_type: SchemaTypeDatasetsRequestOrStr = Field(alias="schemaType")
    """Versioned schema type governing the structure of examples. Immutable after creation."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="kmsKeyArn")
    """Optional KMS key ARN for server-side encryption on service Amazon S3 writes."""

    tags: Optional[dict[str, str]] = UNSET
    """A map of tag keys and values to assign to the dataset."""


class DatasetsRequestDict(TypedDict):
    client_token: NotRequired[str]
    dataset_name: str
    description: NotRequired[str]
    source: DataSourceTypeDict
    schema_type: SchemaTypeDatasetsRequestOrStr
    kms_key_arn: NotRequired[str]
    tags: NotRequired[dict[str, str]]
