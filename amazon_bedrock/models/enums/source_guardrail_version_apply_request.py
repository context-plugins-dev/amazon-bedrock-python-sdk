from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SourceGuardrailVersionApplyRequest(str, Enum):
    """The source of data used in the request to apply the guardrail."""

    INPUT = "INPUT"
    OUTPUT = "OUTPUT"

    __str__ = str.__str__


SourceGuardrailVersionApplyRequestOrStr: TypeAlias = Annotated[
    SourceGuardrailVersionApplyRequest | str, open_enum_validator(SourceGuardrailVersionApplyRequest)
]
