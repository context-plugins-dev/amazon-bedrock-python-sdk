from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusExtractionJobMetadata(str, Enum):
    """The current status of the extraction job."""

    FAILED = "FAILED"

    __str__ = str.__str__


StatusExtractionJobMetadataOrStr: TypeAlias = Annotated[
    StatusExtractionJobMetadata | str, open_enum_validator(StatusExtractionJobMetadata)
]
