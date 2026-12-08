from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuthorizationPrivateKeySourceStripePrivyConfigurationInput(str, Enum):
    """The source type of the authorization private key. Use MANAGED if the secret is managed by the service, or
    EXTERNAL if you manage the secret yourself in Amazon Web Services Secrets Manager."""

    MANAGED = "MANAGED"
    EXTERNAL = "EXTERNAL"

    __str__ = str.__str__


AuthorizationPrivateKeySourceStripePrivyConfigurationInputOrStr: TypeAlias = Annotated[
    AuthorizationPrivateKeySourceStripePrivyConfigurationInput | str,
    open_enum_validator(AuthorizationPrivateKeySourceStripePrivyConfigurationInput),
]
