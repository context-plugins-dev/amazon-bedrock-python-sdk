from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .harness import Harness, HarnessDict


class UpdateHarnessResponse(SdkBaseModel):
    harness: Harness


class UpdateHarnessResponseDict(TypedDict):
    harness: HarnessDict
