from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SourceTypeAmazonBedrockDocumentsApi(str, Enum):
    """The source of the data to ingest."""

    IN_LINE = "IN_LINE"
    S3_LOCATION = "S3_LOCATION"

    __str__ = str.__str__


SourceTypeAmazonBedrockDocumentsApiOrStr: TypeAlias = Annotated[
    SourceTypeAmazonBedrockDocumentsApi | str, open_enum_validator(SourceTypeAmazonBedrockDocumentsApi)
]
