from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CustomControlAmazonBedrockAgentsApi(str, Enum):
    """To return the action group invocation results directly in the InvokeInlineAgent response, specify
    RETURN_CONTROL."""

    RETURN_CONTROL = "RETURN_CONTROL"

    __str__ = str.__str__


CustomControlAmazonBedrockAgentsApiOrStr: TypeAlias = Annotated[
    CustomControlAmazonBedrockAgentsApi | str, open_enum_validator(CustomControlAmazonBedrockAgentsApi)
]
