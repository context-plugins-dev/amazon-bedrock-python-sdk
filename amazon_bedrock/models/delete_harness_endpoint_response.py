from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .harness_endpoint import HarnessEndpoint, HarnessEndpointDict


class DeleteHarnessEndpointResponse(SdkBaseModel):
    endpoint: HarnessEndpoint


class DeleteHarnessEndpointResponseDict(TypedDict):
    endpoint: HarnessEndpointDict
