from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AppSecretSource(str, Enum):
    """The source type of the app secret. Either MANAGED if the secret is managed by the service, or EXTERNAL if managed
    by the user in Amazon Web Services Secrets Manager."""

    MANAGED = "MANAGED"
    EXTERNAL = "EXTERNAL"

    __str__ = str.__str__


AppSecretSourceOrStr: TypeAlias = Annotated[AppSecretSource | str, open_enum_validator(AppSecretSource)]
