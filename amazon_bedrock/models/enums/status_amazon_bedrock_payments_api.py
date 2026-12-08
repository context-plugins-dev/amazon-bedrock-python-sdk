from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonBedrockPaymentsApi(str, Enum):
    """The current status of this payment instrument."""

    INITIATED = "INITIATED"
    ACTIVE = "ACTIVE"
    FAILED = "FAILED"
    DELETED = "DELETED"
    BLOCKED = "BLOCKED"

    __str__ = str.__str__


StatusAmazonBedrockPaymentsApiOrStr: TypeAlias = Annotated[
    StatusAmazonBedrockPaymentsApi | str, open_enum_validator(StatusAmazonBedrockPaymentsApi)
]
