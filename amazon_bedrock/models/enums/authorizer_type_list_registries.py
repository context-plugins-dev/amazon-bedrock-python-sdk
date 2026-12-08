from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuthorizerTypeListRegistries(str, Enum):
    CUSTOM_JWT = "CUSTOM_JWT"
    AWS_IAM = "AWS_IAM"

    __str__ = str.__str__


AuthorizerTypeListRegistriesOrStr: TypeAlias = Annotated[
    AuthorizerTypeListRegistries | str, open_enum_validator(AuthorizerTypeListRegistries)
]
