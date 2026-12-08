from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonBedrockPolicyEnginesApi(str, Enum):
    """The current status of the policy engine. A status of ACTIVE indicates the policy engine is ready for use."""

    CREATING = "CREATING"
    ACTIVE = "ACTIVE"
    UPDATING = "UPDATING"
    DELETING = "DELETING"
    CREATE_FAILED = "CREATE_FAILED"
    UPDATE_FAILED = "UPDATE_FAILED"
    DELETE_FAILED = "DELETE_FAILED"

    __str__ = str.__str__


StatusAmazonBedrockPolicyEnginesApiOrStr: TypeAlias = Annotated[
    StatusAmazonBedrockPolicyEnginesApi | str, open_enum_validator(StatusAmazonBedrockPolicyEnginesApi)
]
