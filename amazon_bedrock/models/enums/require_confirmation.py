from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RequireConfirmation(str, Enum):
    """Contains information if user confirmation is required to invoke the function."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


RequireConfirmationOrStr: TypeAlias = Annotated[RequireConfirmation | str, open_enum_validator(RequireConfirmation)]
