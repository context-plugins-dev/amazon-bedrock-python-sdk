from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InputModalityAmazonBedrockGuardrailsApi(str, Enum):
    TEXT = "TEXT"
    IMAGE = "IMAGE"

    __str__ = str.__str__


InputModalityAmazonBedrockGuardrailsApiOrStr: TypeAlias = Annotated[
    InputModalityAmazonBedrockGuardrailsApi | str, open_enum_validator(InputModalityAmazonBedrockGuardrailsApi)
]
