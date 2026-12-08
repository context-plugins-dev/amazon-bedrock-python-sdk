from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusUpdatePaymentConnectorResponse(str, Enum):
    """The current status of the updated payment connector. Possible values include CREATING, READY, UPDATING, DELETING,
    CREATE_FAILED, UPDATE_FAILED, and DELETE_FAILED."""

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


StatusUpdatePaymentConnectorResponseOrStr: TypeAlias = Annotated[
    StatusUpdatePaymentConnectorResponse | str, open_enum_validator(StatusUpdatePaymentConnectorResponse)
]
