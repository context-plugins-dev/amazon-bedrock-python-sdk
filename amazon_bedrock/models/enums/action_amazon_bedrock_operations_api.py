from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionAmazonBedrockOperationsApi(str, Enum):
    """The action taken by the guardrail."""

    INTERVENED = "INTERVENED"
    NONE = "NONE"

    __str__ = str.__str__


ActionAmazonBedrockOperationsApiOrStr: TypeAlias = Annotated[
    ActionAmazonBedrockOperationsApi | str, open_enum_validator(ActionAmazonBedrockOperationsApi)
]
