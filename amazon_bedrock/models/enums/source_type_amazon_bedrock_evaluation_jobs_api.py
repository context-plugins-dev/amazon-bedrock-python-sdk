from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SourceTypeAmazonBedrockEvaluationJobsApi(str, Enum):
    """The source type of the external source wrapper object."""

    S3 = "S3"
    BYTE_CONTENT = "BYTE_CONTENT"

    __str__ = str.__str__


SourceTypeAmazonBedrockEvaluationJobsApiOrStr: TypeAlias = Annotated[
    SourceTypeAmazonBedrockEvaluationJobsApi | str, open_enum_validator(SourceTypeAmazonBedrockEvaluationJobsApi)
]
