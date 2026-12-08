from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonBedrockOnlineEvaluationConfigsApi(str, Enum):
    """The status of the online evaluation configuration."""

    ACTIVE = "ACTIVE"
    CREATING = "CREATING"
    CREATE_FAILED = "CREATE_FAILED"
    UPDATING = "UPDATING"
    UPDATE_FAILED = "UPDATE_FAILED"
    DELETING = "DELETING"
    ERROR = "ERROR"

    __str__ = str.__str__


StatusAmazonBedrockOnlineEvaluationConfigsApiOrStr: TypeAlias = Annotated[
    StatusAmazonBedrockOnlineEvaluationConfigsApi | str,
    open_enum_validator(StatusAmazonBedrockOnlineEvaluationConfigsApi),
]
