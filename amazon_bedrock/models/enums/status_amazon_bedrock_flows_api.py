from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonBedrockFlowsApi(str, Enum):
    """The status of the flow. When you submit this request, the status will be NotPrepared. If creation fails, the
    status becomes Failed."""

    FAILED = "Failed"
    PREPARED = "Prepared"
    PREPARING = "Preparing"
    NOT_PREPARED = "NotPrepared"

    __str__ = str.__str__


StatusAmazonBedrockFlowsApiOrStr: TypeAlias = Annotated[
    StatusAmazonBedrockFlowsApi | str, open_enum_validator(StatusAmazonBedrockFlowsApi)
]
