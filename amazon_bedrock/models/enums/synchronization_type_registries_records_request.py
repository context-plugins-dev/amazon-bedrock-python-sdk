from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SynchronizationTypeRegistriesRecordsRequest(str, Enum):
    """The type of synchronization to use for keeping the record metadata up to date from an external source. Possible
    values include FROM_URL and NONE."""

    URL = "URL"

    __str__ = str.__str__


SynchronizationTypeRegistriesRecordsRequestOrStr: TypeAlias = Annotated[
    SynchronizationTypeRegistriesRecordsRequest | str, open_enum_validator(SynchronizationTypeRegistriesRecordsRequest)
]
