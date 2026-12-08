from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionInvocationType(str, Enum):
    """Contains information about the API operation to invoke."""

    RESULT = "RESULT"
    USER_CONFIRMATION = "USER_CONFIRMATION"
    USER_CONFIRMATION_AND_RESULT = "USER_CONFIRMATION_AND_RESULT"

    __str__ = str.__str__


ActionInvocationTypeOrStr: TypeAlias = Annotated[ActionInvocationType | str, open_enum_validator(ActionInvocationType)]
