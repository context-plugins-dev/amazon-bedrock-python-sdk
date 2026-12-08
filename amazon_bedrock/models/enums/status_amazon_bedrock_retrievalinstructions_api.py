from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonBedrockRetrievalinstructionsApi(str, Enum):
    """Always INACTIVE on this response. The content review has not run when this call returns, so the resource is not
    yet usable."""

    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


StatusAmazonBedrockRetrievalinstructionsApiOrStr: TypeAlias = Annotated[
    StatusAmazonBedrockRetrievalinstructionsApi | str, open_enum_validator(StatusAmazonBedrockRetrievalinstructionsApi)
]
