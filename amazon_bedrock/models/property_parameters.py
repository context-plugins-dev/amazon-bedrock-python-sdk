from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .parameter import Parameter, ParameterDict


class PropertyParameters(SdkBaseModel):
    properties: Optional[list[Parameter]] = UNSET
    """A list of parameters in the request body."""


class PropertyParametersDict(TypedDict):
    properties: NotRequired[list[ParameterDict]]
