from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ModeDataRetentionRequest(str, Enum):
    """The data retention mode to set for the account."""

    DEFAULT = "default"
    NONE = "none"
    AWS_REVIEW = "aws_review"
    PROVIDER_DATA_SHARE = "provider_data_share"
    INHERIT = "inherit"

    __str__ = str.__str__


ModeDataRetentionRequestOrStr: TypeAlias = Annotated[
    ModeDataRetentionRequest | str, open_enum_validator(ModeDataRetentionRequest)
]
