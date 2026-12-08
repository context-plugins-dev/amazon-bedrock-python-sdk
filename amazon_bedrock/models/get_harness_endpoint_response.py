from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .harness_endpoint import HarnessEndpoint, HarnessEndpointDict


class GetHarnessEndpointResponse(SdkBaseModel):
    endpoint: HarnessEndpoint


class GetHarnessEndpointResponseDict(TypedDict):
    endpoint: HarnessEndpointDict
