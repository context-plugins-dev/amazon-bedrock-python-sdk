from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .supplemental_data_storage_location import SupplementalDataStorageLocation, SupplementalDataStorageLocationDict


class SupplementalDataStorageConfiguration(SdkBaseModel):
    storage_locations: list[SupplementalDataStorageLocation] = Field(alias="storageLocations")
    """A list of objects specifying storage locations for multimedia content (images, audio, and video) extracted from
    multimodal documents in your data source."""


class SupplementalDataStorageConfigurationDict(TypedDict):
    storage_locations: list[SupplementalDataStorageLocationDict]
