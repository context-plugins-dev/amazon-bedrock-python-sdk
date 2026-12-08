from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class WorkloadIdentityDetails(SdkBaseModel):
    workload_identity_arn: str = Field(alias="workloadIdentityArn")
    """The ARN associated with the workload identity."""


class WorkloadIdentityDetailsDict(TypedDict):
    workload_identity_arn: str
