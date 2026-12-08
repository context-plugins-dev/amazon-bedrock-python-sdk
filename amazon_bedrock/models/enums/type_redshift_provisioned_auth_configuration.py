from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeRedshiftProvisionedAuthConfiguration(str, Enum):
    """The type of authentication to use."""

    IAM = "IAM"
    USERNAME_PASSWORD = "USERNAME_PASSWORD"
    USERNAME = "USERNAME"

    __str__ = str.__str__


TypeRedshiftProvisionedAuthConfigurationOrStr: TypeAlias = Annotated[
    TypeRedshiftProvisionedAuthConfiguration | str, open_enum_validator(TypeRedshiftProvisionedAuthConfiguration)
]
