from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ModeAmazonBedrockRulesApi(str, Enum):
    """Specifies whether you want the circuit breaker turned on. To turn it off, set this value to DISABLED. The default
    is ENABLED."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


ModeAmazonBedrockRulesApiOrStr: TypeAlias = Annotated[
    ModeAmazonBedrockRulesApi | str, open_enum_validator(ModeAmazonBedrockRulesApi)
]
