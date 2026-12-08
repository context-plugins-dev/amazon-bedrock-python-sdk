from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OfferType(str, Enum):
    ALL = "ALL"
    PUBLIC = "PUBLIC"

    __str__ = str.__str__


OfferTypeOrStr: TypeAlias = Annotated[OfferType | str, open_enum_validator(OfferType)]
