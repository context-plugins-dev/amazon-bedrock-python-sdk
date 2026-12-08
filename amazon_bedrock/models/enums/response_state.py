from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResponseState(str, Enum):
    """Controls the final response state returned to end user when API/Function execution failed. When this state is
    FAILURE, the request would fail with dependency failure exception. When this state is REPROMPT, the API/function
    response will be sent to model for re-prompt"""

    FAILURE = "FAILURE"
    REPROMPT = "REPROMPT"

    __str__ = str.__str__


ResponseStateOrStr: TypeAlias = Annotated[ResponseState | str, open_enum_validator(ResponseState)]
