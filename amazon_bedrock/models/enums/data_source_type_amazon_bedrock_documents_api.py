from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DataSourceTypeAmazonBedrockDocumentsApi(str, Enum):
    """The type of data source connected to the knowledge base that contains the document."""

    CUSTOM = "CUSTOM"
    S3 = "S3"

    __str__ = str.__str__


DataSourceTypeAmazonBedrockDocumentsApiOrStr: TypeAlias = Annotated[
    DataSourceTypeAmazonBedrockDocumentsApi | str, open_enum_validator(DataSourceTypeAmazonBedrockDocumentsApi)
]
