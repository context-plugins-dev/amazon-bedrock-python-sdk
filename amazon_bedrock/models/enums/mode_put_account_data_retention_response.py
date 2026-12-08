from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ModePutAccountDataRetentionResponse(str, Enum):
    """The data retention mode set for the account."""

    DEFAULT = "default"
    NONE = "none"
    AWS_REVIEW = "aws_review"
    PROVIDER_DATA_SHARE = "provider_data_share"
    INHERIT = "inherit"

    __str__ = str.__str__


ModePutAccountDataRetentionResponseOrStr: TypeAlias = Annotated[
    ModePutAccountDataRetentionResponse | str, open_enum_validator(ModePutAccountDataRetentionResponse)
]
