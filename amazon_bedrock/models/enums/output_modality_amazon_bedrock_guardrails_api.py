from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OutputModalityAmazonBedrockGuardrailsApi(str, Enum):
    TEXT = "TEXT"
    IMAGE = "IMAGE"

    __str__ = str.__str__


OutputModalityAmazonBedrockGuardrailsApiOrStr: TypeAlias = Annotated[
    OutputModalityAmazonBedrockGuardrailsApi | str, open_enum_validator(OutputModalityAmazonBedrockGuardrailsApi)
]
