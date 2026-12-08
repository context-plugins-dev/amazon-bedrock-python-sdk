from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class WorkloadIdentityType(SdkBaseModel):
    name: str
    """The name of the workload identity."""

    workload_identity_arn: str = Field(alias="workloadIdentityArn")
    """The Amazon Resource Name (ARN) of the workload identity."""


class WorkloadIdentityTypeDict(TypedDict):
    name: str
    workload_identity_arn: str
