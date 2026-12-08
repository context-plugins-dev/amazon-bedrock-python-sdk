from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.source_stage import SourceStageOrStr
from .enums.target_stage import TargetStageOrStr


class BlueprintsCopyStageRequest(SdkBaseModel):
    source_stage: SourceStageOrStr = Field(alias="sourceStage")
    """Source stage to copy from"""

    target_stage: TargetStageOrStr = Field(alias="targetStage")
    """Target stage to copy to"""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """Client token for idempotency"""


class BlueprintsCopyStageRequestDict(TypedDict):
    source_stage: SourceStageOrStr
    target_stage: TargetStageOrStr
    client_token: NotRequired[str]
