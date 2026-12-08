from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .updated_description import UpdatedDescription, UpdatedDescriptionDict


class PolicyEnginesRequestUpdatePolicyEngine(SdkBaseModel):
    description: Optional[UpdatedDescription] = UNSET


class PolicyEnginesRequestUpdatePolicyEngineDict(TypedDict):
    description: NotRequired[UpdatedDescriptionDict]
