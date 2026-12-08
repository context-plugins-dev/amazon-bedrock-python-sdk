from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusPrepareFlowResponse(str, Enum):
    """The status of the flow. When you submit this request, the status will be NotPrepared. If preparation succeeds,
    the status becomes Prepared. If it fails, the status becomes FAILED."""

    FAILED = "Failed"
    PREPARED = "Prepared"
    PREPARING = "Preparing"
    NOT_PREPARED = "NotPrepared"

    __str__ = str.__str__


StatusPrepareFlowResponseOrStr: TypeAlias = Annotated[
    StatusPrepareFlowResponse | str, open_enum_validator(StatusPrepareFlowResponse)
]
