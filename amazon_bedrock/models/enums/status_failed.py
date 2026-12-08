from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusFailed(str, Enum):
    """The status of the flow."""

    FAILED = "Failed"
    PREPARED = "Prepared"
    PREPARING = "Preparing"
    NOT_PREPARED = "NotPrepared"

    __str__ = str.__str__


StatusFailedOrStr: TypeAlias = Annotated[StatusFailed | str, open_enum_validator(StatusFailed)]
