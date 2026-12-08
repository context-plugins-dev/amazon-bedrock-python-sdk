from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .api_schema_configuration import ApiSchemaConfiguration, ApiSchemaConfigurationDict


class HttpApiSchemaConfiguration(SdkBaseModel):
    source: ApiSchemaConfiguration
    """Exactly one member is set."""


class HttpApiSchemaConfigurationDict(TypedDict):
    source: ApiSchemaConfigurationDict
