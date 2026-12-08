from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OutputFormatAmazonBedrockOperationsApi(str, Enum):
    """The output format for the content. You can specify one of the following values: RAW Returns the original
    document, or the selected image if you specify mediaId. EXTRACTED Returns parsed document text as JSON. If you omit
    this parameter, the default is RAW. You can't use EXTRACTED with mediaId."""

    RAW = "RAW"
    EXTRACTED = "EXTRACTED"

    __str__ = str.__str__


OutputFormatAmazonBedrockOperationsApiOrStr: TypeAlias = Annotated[
    OutputFormatAmazonBedrockOperationsApi | str, open_enum_validator(OutputFormatAmazonBedrockOperationsApi)
]
