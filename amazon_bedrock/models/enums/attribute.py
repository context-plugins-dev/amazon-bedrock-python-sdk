from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Attribute(str, Enum):
    """The name of field or attribute to apply sorting of data."""

    STATUS = "STATUS"
    STARTED_AT = "STARTED_AT"

    __str__ = str.__str__


AttributeOrStr: TypeAlias = Annotated[Attribute | str, open_enum_validator(Attribute)]
