from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ApprovalConfiguration(SdkBaseModel):
    auto_approval: Optional[bool] = Field(default=UNSET, alias="autoApproval")
    """Whether registry records are auto-approved. When set to true, records are automatically approved upon creation.
    When set to false (the default), records require explicit approval for security purposes."""


class ApprovalConfigurationDict(TypedDict):
    auto_approval: NotRequired[bool]
