from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.failure_mode import FailureModeOrStr


class WafConfiguration(SdkBaseModel):
    failure_mode: Optional[FailureModeOrStr] = Field(default=UNSET, alias="failureMode")
    """The failure mode that determines how the gateway handles requests when Amazon Web Services WAF is unreachable or
    times out. Valid values include: FAIL_CLOSE - The gateway blocks requests when Amazon Web Services WAF cannot be
    evaluated. FAIL_OPEN - The gateway allows requests when Amazon Web Services WAF cannot be evaluated."""


class WafConfigurationDict(TypedDict):
    failure_mode: NotRequired[FailureModeOrStr]
