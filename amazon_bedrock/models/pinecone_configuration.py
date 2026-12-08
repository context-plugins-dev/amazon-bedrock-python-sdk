from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .pinecone_field_mapping import PineconeFieldMapping, PineconeFieldMappingDict


class PineconeConfiguration(SdkBaseModel):
    connection_string: str = Field(alias="connectionString")
    """The endpoint URL for your index management page."""

    credentials_secret_arn: str = Field(alias="credentialsSecretArn")
    """The Amazon Resource Name (ARN) of the secret that you created in Secrets Manager that is linked to your Pinecone
    API key."""

    namespace: Optional[str] = UNSET
    """The namespace to be used to write new data to your database."""

    field_mapping: PineconeFieldMapping = Field(alias="fieldMapping")


class PineconeConfigurationDict(TypedDict):
    connection_string: str
    credentials_secret_arn: str
    namespace: NotRequired[str]
    field_mapping: PineconeFieldMappingDict
