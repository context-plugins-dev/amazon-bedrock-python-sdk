from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GuardrailOwnership(str, Enum):
    """The ownership type of the guardrail, indicating whether it is owned by the requesting account or is a
    cross-account guardrail shared from another AWS account."""

    SELF = "SELF"
    CROSS_ACCOUNT = "CROSS_ACCOUNT"

    __str__ = str.__str__


GuardrailOwnershipOrStr: TypeAlias = Annotated[GuardrailOwnership | str, open_enum_validator(GuardrailOwnership)]
