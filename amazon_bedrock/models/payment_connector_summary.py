from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.provision_mode_amazon_bedrock_operations_api import ProvisionModeAmazonBedrockOperationsApiOrStr
from .enums.status_payment_connector_summary import StatusPaymentConnectorSummaryOrStr
from .enums.type_payment_connector_summary import TypePaymentConnectorSummaryOrStr


class PaymentConnectorSummary(SdkBaseModel):
    payment_connector_id: str = Field(alias="paymentConnectorId")
    """The unique identifier of the payment connector."""

    name: str
    """The name of the payment connector."""

    type_: TypePaymentConnectorSummaryOrStr = Field(alias="type")
    """The type of the payment connector, which determines the payment provider integration."""

    provision_mode: Optional[ProvisionModeAmazonBedrockOperationsApiOrStr] = Field(default=UNSET, alias="provisionMode")
    """Specifies how the payment connector was provisioned. Payment connectors that were created before this field was
    available return MANUAL. MANUAL - You provided the credential provider configurations, so you own the credentials.
    QUICK_CREATE - AgentCore provisioned the credential provider for you, so the credentials are service-managed and you
    can rotate them with RotatePaymentConnectorCredentials."""

    status: StatusPaymentConnectorSummaryOrStr
    """The current status of the payment connector. Possible values include CREATING, READY, UPDATING, DELETING,
    CREATE_FAILED, UPDATE_FAILED, and DELETE_FAILED."""

    last_updated_at: RFC3339DateTime = Field(alias="lastUpdatedAt")
    """The timestamp when the payment connector was last updated."""


class PaymentConnectorSummaryDict(TypedDict):
    payment_connector_id: str
    name: str
    type_: TypePaymentConnectorSummaryOrStr
    provision_mode: NotRequired[ProvisionModeAmazonBedrockOperationsApiOrStr]
    status: StatusPaymentConnectorSummaryOrStr
    last_updated_at: RFC3339DateTime
