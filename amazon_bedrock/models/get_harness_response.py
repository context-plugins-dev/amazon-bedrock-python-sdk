from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .harness import Harness, HarnessDict


class GetHarnessResponse(SdkBaseModel):
    harness: Harness


class GetHarnessResponseDict(TypedDict):
    harness: HarnessDict
