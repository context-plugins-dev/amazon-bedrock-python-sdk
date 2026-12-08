from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MethodApiGatewayToolFilter(str, Enum):
    GET = "GET"
    DELETE = "DELETE"
    HEAD = "HEAD"
    OPTIONS = "OPTIONS"
    PATCH = "PATCH"
    PUT = "PUT"
    POST = "POST"

    __str__ = str.__str__


MethodApiGatewayToolFilterOrStr: TypeAlias = Annotated[
    MethodApiGatewayToolFilter | str, open_enum_validator(MethodApiGatewayToolFilter)
]
