from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusExtractionJobFilterInput(str, Enum):
    """The status of the extraction job. If specified, only extraction jobs with this status are returned."""

    FAILED = "FAILED"

    __str__ = str.__str__


StatusExtractionJobFilterInputOrStr: TypeAlias = Annotated[
    StatusExtractionJobFilterInput | str, open_enum_validator(StatusExtractionJobFilterInput)
]
