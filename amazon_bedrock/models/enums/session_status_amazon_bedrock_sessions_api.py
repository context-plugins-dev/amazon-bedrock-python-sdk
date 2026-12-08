from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SessionStatusAmazonBedrockSessionsApi(str, Enum):
    """The current status of the session."""

    ACTIVE = "ACTIVE"
    EXPIRED = "EXPIRED"
    ENDED = "ENDED"

    __str__ = str.__str__


SessionStatusAmazonBedrockSessionsApiOrStr: TypeAlias = Annotated[
    SessionStatusAmazonBedrockSessionsApi | str, open_enum_validator(SessionStatusAmazonBedrockSessionsApi)
]
