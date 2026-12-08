from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .harness import Harness, HarnessDict


class DeleteHarnessResponse(SdkBaseModel):
    harness: Optional[Harness] = UNSET


class DeleteHarnessResponseDict(TypedDict):
    harness: NotRequired[HarnessDict]
