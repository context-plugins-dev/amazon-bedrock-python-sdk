from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TraceAmazonBedrockConverseApi(str, Enum):
    """The trace behavior for the guardrail."""

    ENABLED = "enabled"
    DISABLED = "disabled"
    ENABLED_FULL = "enabled_full"

    __str__ = str.__str__


TraceAmazonBedrockConverseApiOrStr: TypeAlias = Annotated[
    TraceAmazonBedrockConverseApi | str, open_enum_validator(TraceAmazonBedrockConverseApi)
]
