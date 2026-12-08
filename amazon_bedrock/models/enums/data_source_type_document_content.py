from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DataSourceTypeDocumentContent(str, Enum):
    """The type of data source that is connected to the knowledge base to which to ingest this document."""

    CUSTOM = "CUSTOM"
    S3 = "S3"

    __str__ = str.__str__


DataSourceTypeDocumentContentOrStr: TypeAlias = Annotated[
    DataSourceTypeDocumentContent | str, open_enum_validator(DataSourceTypeDocumentContent)
]
