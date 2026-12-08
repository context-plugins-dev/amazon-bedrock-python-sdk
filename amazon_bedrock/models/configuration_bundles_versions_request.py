from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .version_filter import VersionFilter, VersionFilterDict


class ConfigurationBundlesVersionsRequest(SdkBaseModel):
    filter: Optional[VersionFilter] = UNSET


class ConfigurationBundlesVersionsRequestDict(TypedDict):
    filter: NotRequired[VersionFilterDict]
