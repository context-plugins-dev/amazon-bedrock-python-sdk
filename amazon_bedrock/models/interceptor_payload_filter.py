from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .interceptor_payload_exclusion_selector import (
    InterceptorPayloadExclusionSelector,
    InterceptorPayloadExclusionSelectorDict,
)


class InterceptorPayloadFilter(SdkBaseModel):
    exclude: list[InterceptorPayloadExclusionSelector]
    """The list of selectors that identify payload fields to exclude from the interceptor input."""


class InterceptorPayloadFilterDict(TypedDict):
    exclude: list[InterceptorPayloadExclusionSelectorDict]
