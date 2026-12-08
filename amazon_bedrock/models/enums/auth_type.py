from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuthType(str, Enum):
    """The supported authentication type to authenticate and connect to your Confluence instance."""

    BASIC = "BASIC"
    OAUTH2_CLIENT_CREDENTIALS = "OAUTH2_CLIENT_CREDENTIALS"

    __str__ = str.__str__


AuthTypeOrStr: TypeAlias = Annotated[AuthType | str, open_enum_validator(AuthType)]
