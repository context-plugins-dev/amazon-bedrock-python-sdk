from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SortByAmazonBedrockAsyncInvokeApi(str, Enum):
    SUBMISSION_TIME = "SubmissionTime"

    __str__ = str.__str__


SortByAmazonBedrockAsyncInvokeApiOrStr: TypeAlias = Annotated[
    SortByAmazonBedrockAsyncInvokeApi | str, open_enum_validator(SortByAmazonBedrockAsyncInvokeApi)
]
