from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAgreementAvailability(str, Enum):
    """Status of the agreement."""

    AVAILABLE = "AVAILABLE"
    PENDING = "PENDING"
    NOT_AVAILABLE = "NOT_AVAILABLE"
    ERROR = "ERROR"

    __str__ = str.__str__


StatusAgreementAvailabilityOrStr: TypeAlias = Annotated[
    StatusAgreementAvailability | str, open_enum_validator(StatusAgreementAvailability)
]
