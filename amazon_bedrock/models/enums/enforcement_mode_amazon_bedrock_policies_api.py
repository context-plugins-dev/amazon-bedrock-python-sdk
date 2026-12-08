from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EnforcementModeAmazonBedrockPoliciesApi(str, Enum):
    """The enforcement mode of the created policy."""

    ACTIVE = "ACTIVE"
    LOG_ONLY = "LOG_ONLY"

    __str__ = str.__str__


EnforcementModeAmazonBedrockPoliciesApiOrStr: TypeAlias = Annotated[
    EnforcementModeAmazonBedrockPoliciesApi | str, open_enum_validator(EnforcementModeAmazonBedrockPoliciesApi)
]
