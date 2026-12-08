from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .property_parameters import PropertyParameters, PropertyParametersDict


class ApiRequestBody(SdkBaseModel):
    content: Optional[dict[str, PropertyParameters]] = UNSET
    """The content of the request body. The key of the object in this field is a media type defining the format of the
    request body."""


class ApiRequestBodyDict(TypedDict):
    content: NotRequired[dict[str, PropertyParametersDict]]
