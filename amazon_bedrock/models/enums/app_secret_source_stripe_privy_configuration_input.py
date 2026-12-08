from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AppSecretSourceStripePrivyConfigurationInput(str, Enum):
    """The source type of the app secret. Use MANAGED if the secret is managed by the service, or EXTERNAL if you manage
    the secret yourself in Amazon Web Services Secrets Manager."""

    MANAGED = "MANAGED"
    EXTERNAL = "EXTERNAL"

    __str__ = str.__str__


AppSecretSourceStripePrivyConfigurationInputOrStr: TypeAlias = Annotated[
    AppSecretSourceStripePrivyConfigurationInput | str,
    open_enum_validator(AppSecretSourceStripePrivyConfigurationInput),
]
