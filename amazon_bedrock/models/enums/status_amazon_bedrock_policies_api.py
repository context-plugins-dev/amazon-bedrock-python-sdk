from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonBedrockPoliciesApi(str, Enum):
    """The current status of the policy. A status of ACTIVE indicates the policy is ready for use."""

    CREATING = "CREATING"
    ACTIVE = "ACTIVE"
    UPDATING = "UPDATING"
    DELETING = "DELETING"
    CREATE_FAILED = "CREATE_FAILED"
    UPDATE_FAILED = "UPDATE_FAILED"
    DELETE_FAILED = "DELETE_FAILED"

    __str__ = str.__str__


StatusAmazonBedrockPoliciesApiOrStr: TypeAlias = Annotated[
    StatusAmazonBedrockPoliciesApi | str, open_enum_validator(StatusAmazonBedrockPoliciesApi)
]
