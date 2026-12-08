from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Oauth2Flow(str, Enum):
    """The type of flow to be performed."""

    USER_FEDERATION = "USER_FEDERATION"
    M2_M = "M2M"
    ON_BEHALF_OF_TOKEN_EXCHANGE = "ON_BEHALF_OF_TOKEN_EXCHANGE"

    __str__ = str.__str__


Oauth2FlowOrStr: TypeAlias = Annotated[Oauth2Flow | str, open_enum_validator(Oauth2Flow)]
