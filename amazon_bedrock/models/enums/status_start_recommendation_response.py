from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusStartRecommendationResponse(str, Enum):
    """The status of the recommendation."""

    PENDING = "PENDING"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    DELETING = "DELETING"

    __str__ = str.__str__


StatusStartRecommendationResponseOrStr: TypeAlias = Annotated[
    StatusStartRecommendationResponse | str, open_enum_validator(StatusStartRecommendationResponse)
]
