from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .harness import Harness, HarnessDict


class CreateHarnessResponse(SdkBaseModel):
    harness: Harness


class CreateHarnessResponseDict(TypedDict):
    harness: HarnessDict
