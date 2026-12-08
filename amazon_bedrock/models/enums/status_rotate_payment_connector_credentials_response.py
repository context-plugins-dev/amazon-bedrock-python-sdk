from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusRotatePaymentConnectorCredentialsResponse(str, Enum):
    """The current status of the payment connector, which is READY after a successful rotation."""

    CREATING = "CREATING"
    UPDATING = "UPDATING"
    DELETING = "DELETING"
    READY = "READY"
    CREATE_FAILED = "CREATE_FAILED"
    UPDATE_FAILED = "UPDATE_FAILED"
    DELETE_FAILED = "DELETE_FAILED"
    AWS_MARKETPLACE_SUBSCRIPTION_REQUIRED = "AWS_MARKETPLACE_SUBSCRIPTION_REQUIRED"
    PENDING_AUTHENTICATION = "PENDING_AUTHENTICATION"
    PROVISIONING = "PROVISIONING"
    AUTHENTICATION_EXPIRED = "AUTHENTICATION_EXPIRED"
    AUTHENTICATION_FAILED = "AUTHENTICATION_FAILED"

    __str__ = str.__str__


StatusRotatePaymentConnectorCredentialsResponseOrStr: TypeAlias = Annotated[
    StatusRotatePaymentConnectorCredentialsResponse | str,
    open_enum_validator(StatusRotatePaymentConnectorCredentialsResponse),
]
