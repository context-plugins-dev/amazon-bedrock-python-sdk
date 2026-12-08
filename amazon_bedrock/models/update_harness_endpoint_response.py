from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .harness_endpoint import HarnessEndpoint, HarnessEndpointDict


class UpdateHarnessEndpointResponse(SdkBaseModel):
    endpoint: HarnessEndpoint


class UpdateHarnessEndpointResponseDict(TypedDict):
    endpoint: HarnessEndpointDict
