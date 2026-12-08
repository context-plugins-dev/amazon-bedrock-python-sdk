from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmznBedrockTrace(str, Enum):
    ENABLED = "ENABLED"
    DISABLED = "DISABLED"
    ENABLED_FULL = "ENABLED_FULL"

    __str__ = str.__str__


XAmznBedrockTraceOrStr: TypeAlias = Annotated[XAmznBedrockTrace | str, open_enum_validator(XAmznBedrockTrace)]
