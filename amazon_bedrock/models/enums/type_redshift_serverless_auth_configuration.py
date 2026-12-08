from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeRedshiftServerlessAuthConfiguration(str, Enum):
    """The type of authentication to use."""

    IAM = "IAM"
    USERNAME_PASSWORD = "USERNAME_PASSWORD"

    __str__ = str.__str__


TypeRedshiftServerlessAuthConfigurationOrStr: TypeAlias = Annotated[
    TypeRedshiftServerlessAuthConfiguration | str, open_enum_validator(TypeRedshiftServerlessAuthConfiguration)
]
