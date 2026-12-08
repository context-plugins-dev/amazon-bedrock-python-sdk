from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProvisionMode(str, Enum):
    """Specifies how the payment connector was provisioned. Payment connectors that were created before this field was
    available return MANUAL. MANUAL - You provided the credential provider configurations, so you own the credentials.
    Rotate them with the payment provider, then call UpdatePaymentCredentialProvider. QUICK_CREATE - AgentCore
    provisioned the credential provider for you, so the credentials are service-managed. You can rotate them with
    RotatePaymentConnectorCredentials."""

    MANUAL = "MANUAL"
    QUICK_CREATE = "QUICK_CREATE"

    __str__ = str.__str__


ProvisionModeOrStr: TypeAlias = Annotated[ProvisionMode | str, open_enum_validator(ProvisionMode)]
