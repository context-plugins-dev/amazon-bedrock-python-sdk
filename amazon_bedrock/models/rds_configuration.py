from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .rds_field_mapping import RdsFieldMapping, RdsFieldMappingDict


class RdsConfiguration(SdkBaseModel):
    resource_arn: str = Field(alias="resourceArn")
    """The Amazon Resource Name (ARN) of the vector store."""

    credentials_secret_arn: str = Field(alias="credentialsSecretArn")
    """The Amazon Resource Name (ARN) of the secret that you created in Secrets Manager that is linked to your Amazon
    RDS database."""

    database_name: str = Field(alias="databaseName")
    """The name of your Amazon RDS database."""

    table_name: str = Field(alias="tableName")
    """The name of the table in the database."""

    field_mapping: RdsFieldMapping = Field(alias="fieldMapping")


class RdsConfigurationDict(TypedDict):
    resource_arn: str
    credentials_secret_arn: str
    database_name: str
    table_name: str
    field_mapping: RdsFieldMappingDict
