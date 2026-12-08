from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProvisionModeAmazonBedrockOperationsApi(str, Enum):
    """Specifies how the payment connector was provisioned. Payment connectors that were created before this field was
    available return MANUAL. MANUAL - You provided the credential provider configurations, so you own the credentials.
    QUICK_CREATE - AgentCore provisioned the credential provider for you, so the credentials are service-managed and you
    can rotate them with RotatePaymentConnectorCredentials."""

    MANUAL = "MANUAL"
    QUICK_CREATE = "QUICK_CREATE"

    __str__ = str.__str__


ProvisionModeAmazonBedrockOperationsApiOrStr: TypeAlias = Annotated[
    ProvisionModeAmazonBedrockOperationsApi | str, open_enum_validator(ProvisionModeAmazonBedrockOperationsApi)
]
