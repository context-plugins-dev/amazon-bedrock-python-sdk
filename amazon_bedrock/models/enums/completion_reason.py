from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CompletionReason(str, Enum):
    """The reason that the flow completed."""

    SUCCESS = "SUCCESS"
    INPUT_REQUIRED = "INPUT_REQUIRED"

    __str__ = str.__str__


CompletionReasonOrStr: TypeAlias = Annotated[CompletionReason | str, open_enum_validator(CompletionReason)]
