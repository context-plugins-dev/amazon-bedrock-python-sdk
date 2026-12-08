from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonBedrockConverseApi(str, Enum):
    """The status for the tool result content block. This field is only supported by Amazon Nova and Anthropic Claude 3
    and 4 models."""

    SUCCESS = "success"
    ERROR = "error"

    __str__ = str.__str__


StatusAmazonBedrockConverseApiOrStr: TypeAlias = Annotated[
    StatusAmazonBedrockConverseApi | str, open_enum_validator(StatusAmazonBedrockConverseApi)
]
