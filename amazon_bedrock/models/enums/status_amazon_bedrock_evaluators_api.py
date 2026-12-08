from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonBedrockEvaluatorsApi(str, Enum):
    """The current status of the evaluator."""

    ACTIVE = "ACTIVE"
    CREATING = "CREATING"
    CREATE_FAILED = "CREATE_FAILED"
    UPDATING = "UPDATING"
    UPDATE_FAILED = "UPDATE_FAILED"
    DELETING = "DELETING"

    __str__ = str.__str__


StatusAmazonBedrockEvaluatorsApiOrStr: TypeAlias = Annotated[
    StatusAmazonBedrockEvaluatorsApi | str, open_enum_validator(StatusAmazonBedrockEvaluatorsApi)
]
