from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class FlowTraceNodeActionEvent(SdkBaseModel):
    node_name: str = Field(alias="nodeName")
    """The name of the node that called the operation."""

    timestamp: RFC3339DateTime
    """The date and time that the operation was called."""

    request_id: str = Field(alias="requestId")
    """The ID of the request that the node made to the operation."""

    service_name: str = Field(alias="serviceName")
    """The name of the service that the node called."""

    operation_name: str = Field(alias="operationName")
    """The name of the operation that the node called."""

    operation_request: Optional[dict[str, Any]] = Field(default=UNSET, alias="operationRequest")
    """The request payload sent to the downstream service."""

    operation_response: Optional[dict[str, Any]] = Field(default=UNSET, alias="operationResponse")
    """The response payload received from the downstream service."""


class FlowTraceNodeActionEventDict(TypedDict):
    node_name: str
    timestamp: RFC3339DateTime
    request_id: str
    service_name: str
    operation_name: str
    operation_request: NotRequired[dict[str, Any]]
    operation_response: NotRequired[dict[str, Any]]
