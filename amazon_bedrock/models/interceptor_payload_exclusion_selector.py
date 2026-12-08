from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.field_model import FieldModelOrStr


class InterceptorPayloadExclusionSelector(SdkBaseModel):
    """Exactly one member is set."""

    field: Optional[FieldModelOrStr] = UNSET
    """The field to exclude from the interceptor input."""


class InterceptorPayloadExclusionSelectorDict(TypedDict):
    field: NotRequired[FieldModelOrStr]
