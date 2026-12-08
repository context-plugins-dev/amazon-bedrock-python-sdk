from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OperatorAmazonBedrockSessionsApi(str, Enum):
    """Operator applied to the event metadata filter expression."""

    EQUALS_TO = "EQUALS_TO"
    EXISTS = "EXISTS"
    NOT_EXISTS = "NOT_EXISTS"

    __str__ = str.__str__


OperatorAmazonBedrockSessionsApiOrStr: TypeAlias = Annotated[
    OperatorAmazonBedrockSessionsApi | str, open_enum_validator(OperatorAmazonBedrockSessionsApi)
]
