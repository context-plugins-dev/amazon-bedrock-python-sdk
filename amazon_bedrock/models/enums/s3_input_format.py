from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class S3InputFormat(str, Enum):
    """The format of the input data."""

    JSONL = "JSONL"

    __str__ = str.__str__


S3InputFormatOrStr: TypeAlias = Annotated[S3InputFormat | str, open_enum_validator(S3InputFormat)]
