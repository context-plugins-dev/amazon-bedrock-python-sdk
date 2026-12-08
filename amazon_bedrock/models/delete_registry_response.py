from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_amazon_bedrock_registries_api import StatusAmazonBedrockRegistriesApiOrStr


class DeleteRegistryResponse(SdkBaseModel):
    status: StatusAmazonBedrockRegistriesApiOrStr
    """The current status of the registry, set to DELETING when deletion is initiated. For a list of all possible
    registry statuses, see the RegistryStatus data type."""


class DeleteRegistryResponseDict(TypedDict):
    status: StatusAmazonBedrockRegistriesApiOrStr
