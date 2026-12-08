from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EnrichmentStrategyConfiguration(SdkBaseModel):
    method: Literal["CHUNK_ENTITY_EXTRACTION"] = "CHUNK_ENTITY_EXTRACTION"
    """The method used for the context enrichment strategy."""


class EnrichmentStrategyConfigurationDict(TypedDict):
    method: Literal["CHUNK_ENTITY_EXTRACTION"]
