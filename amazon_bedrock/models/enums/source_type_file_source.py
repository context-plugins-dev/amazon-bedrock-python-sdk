from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SourceTypeFileSource(str, Enum):
    """The source type of the files to attach."""

    S3 = "S3"
    BYTE_CONTENT = "BYTE_CONTENT"

    __str__ = str.__str__


SourceTypeFileSourceOrStr: TypeAlias = Annotated[SourceTypeFileSource | str, open_enum_validator(SourceTypeFileSource)]
