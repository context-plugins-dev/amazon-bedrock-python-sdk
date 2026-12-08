from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .provider_prefix import ProviderPrefix, ProviderPrefixDict


class ModelMapping(SdkBaseModel):
    provider_prefix: Optional[ProviderPrefix] = Field(default=UNSET, alias="providerPrefix")


class ModelMappingDict(TypedDict):
    provider_prefix: NotRequired[ProviderPrefixDict]
