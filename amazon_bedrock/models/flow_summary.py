from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_variant_gnprsa import StatusVariantGnprsaOrStr


class FlowSummary(SdkBaseModel):
    name: str
    """The name of the flow."""

    description: Optional[str] = UNSET
    """A description of the flow."""

    id: str
    """The unique identifier of the flow."""

    arn: str
    """The Amazon Resource Name (ARN) of the flow."""

    status: StatusVariantGnprsaOrStr
    """The status of the flow. The following statuses are possible: NotPrepared – The flow has been created or updated,
    but hasn't been prepared. If you just created the flow, you can't test it. If you updated the flow, the DRAFT
    version won't contain the latest changes for testing. Send a PrepareFlow request to package the latest changes into
    the DRAFT version. Preparing – The flow is being prepared so that the DRAFT version contains the latest changes for
    testing. Prepared – The flow is prepared and the DRAFT version contains the latest changes for testing. Failed – The
    last API operation that you"""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The time at which the flow was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The time at which the flow was last updated."""

    version: str
    """The latest version of the flow."""


class FlowSummaryDict(TypedDict):
    name: str
    description: NotRequired[str]
    id: str
    arn: str
    status: StatusVariantGnprsaOrStr
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    version: str
