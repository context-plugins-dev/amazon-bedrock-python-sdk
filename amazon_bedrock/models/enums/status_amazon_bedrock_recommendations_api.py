from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonBedrockRecommendationsApi(str, Enum):
    """The status of the recommendation deletion operation."""

    PENDING = "PENDING"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    DELETING = "DELETING"

    __str__ = str.__str__


StatusAmazonBedrockRecommendationsApiOrStr: TypeAlias = Annotated[
    StatusAmazonBedrockRecommendationsApi | str, open_enum_validator(StatusAmazonBedrockRecommendationsApi)
]
