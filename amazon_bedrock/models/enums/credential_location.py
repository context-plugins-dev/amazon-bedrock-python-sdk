from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CredentialLocation(str, Enum):
    """The location of the API key credential. This field specifies where in the request the API key should be
    placed."""

    HEADER = "HEADER"
    QUERY_PARAMETER = "QUERY_PARAMETER"

    __str__ = str.__str__


CredentialLocationOrStr: TypeAlias = Annotated[CredentialLocation | str, open_enum_validator(CredentialLocation)]
