from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .orchestration_executor import OrchestrationExecutor, OrchestrationExecutorDict


class CustomOrchestration(SdkBaseModel):
    executor: Optional[OrchestrationExecutor] = UNSET
    """Exactly one member is set."""


class CustomOrchestrationDict(TypedDict):
    executor: NotRequired[OrchestrationExecutorDict]
