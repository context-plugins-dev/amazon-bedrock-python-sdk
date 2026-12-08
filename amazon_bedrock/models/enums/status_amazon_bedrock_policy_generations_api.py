from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonBedrockPolicyGenerationsApi(str, Enum):
    """The current status of the policy generation. This indicates whether the generation is in progress, completed
    successfully, or failed during processing."""

    GENERATING = "GENERATING"
    GENERATED = "GENERATED"
    GENERATE_FAILED = "GENERATE_FAILED"
    DELETE_FAILED = "DELETE_FAILED"

    __str__ = str.__str__


StatusAmazonBedrockPolicyGenerationsApiOrStr: TypeAlias = Annotated[
    StatusAmazonBedrockPolicyGenerationsApi | str, open_enum_validator(StatusAmazonBedrockPolicyGenerationsApi)
]
