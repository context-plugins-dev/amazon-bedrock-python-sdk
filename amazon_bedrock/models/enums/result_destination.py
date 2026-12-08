from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResultDestination(str, Enum):
    """The destination where evaluation results are written. Valid values: DEDICATED_LOG_GROUP (default) – Writes
    results to a dedicated result log group. SOURCE_LOG_GROUP – Writes results back to the log group that the agent
    traces were read from. If you use this value, don't specify logGroupName."""

    DEDICATED_LOG_GROUP = "DEDICATED_LOG_GROUP"
    SOURCE_LOG_GROUP = "SOURCE_LOG_GROUP"

    __str__ = str.__str__


ResultDestinationOrStr: TypeAlias = Annotated[ResultDestination | str, open_enum_validator(ResultDestination)]
