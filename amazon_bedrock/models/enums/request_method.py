from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RequestMethod(str, Enum):
    """The HTTP method for the payment API request."""

    GET = "GET"
    POST = "POST"
    PUT = "PUT"
    DELETE = "DELETE"
    PATCH = "PATCH"

    __str__ = str.__str__


RequestMethodOrStr: TypeAlias = Annotated[RequestMethod | str, open_enum_validator(RequestMethod)]
