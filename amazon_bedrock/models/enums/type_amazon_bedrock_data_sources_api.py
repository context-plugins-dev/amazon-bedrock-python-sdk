from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAmazonBedrockDataSourcesApi(str, Enum):
    """The type of data source."""

    S3 = "S3"
    WEB = "WEB"
    CONFLUENCE = "CONFLUENCE"
    SALESFORCE = "SALESFORCE"
    SHAREPOINT = "SHAREPOINT"
    CUSTOM = "CUSTOM"
    REDSHIFT_METADATA = "REDSHIFT_METADATA"
    MANAGED_KNOWLEDGE_BASE_CONNECTOR = "MANAGED_KNOWLEDGE_BASE_CONNECTOR"

    __str__ = str.__str__


TypeAmazonBedrockDataSourcesApiOrStr: TypeAlias = Annotated[
    TypeAmazonBedrockDataSourcesApi | str, open_enum_validator(TypeAmazonBedrockDataSourcesApi)
]
