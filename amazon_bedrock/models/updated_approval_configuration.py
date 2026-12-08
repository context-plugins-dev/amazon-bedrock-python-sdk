from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .approval_configuration import ApprovalConfiguration, ApprovalConfigurationDict


class UpdatedApprovalConfiguration(SdkBaseModel):
    optional_value: Optional[ApprovalConfiguration] = Field(default=UNSET, alias="optionalValue")


class UpdatedApprovalConfigurationDict(TypedDict):
    optional_value: NotRequired[ApprovalConfigurationDict]
