from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SigningAlgorithm(str, Enum):
    """The algorithm used to sign the JWT client assertion. Valid values are RS256, PS256, and ES256."""

    RS256 = "RS256"
    PS256 = "PS256"
    ES256 = "ES256"

    __str__ = str.__str__


SigningAlgorithmOrStr: TypeAlias = Annotated[SigningAlgorithm | str, open_enum_validator(SigningAlgorithm)]
