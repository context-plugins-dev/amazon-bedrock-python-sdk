from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .updated_descriptors_union import UpdatedDescriptorsUnion, UpdatedDescriptorsUnionDict


class UpdatedDescriptors(SdkBaseModel):
    optional_value: Optional[UpdatedDescriptorsUnion] = Field(default=UNSET, alias="optionalValue")


class UpdatedDescriptorsDict(TypedDict):
    optional_value: NotRequired[UpdatedDescriptorsUnionDict]
