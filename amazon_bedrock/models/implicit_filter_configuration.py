from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .metadata_attribute_schema import MetadataAttributeSchema, MetadataAttributeSchemaDict


class ImplicitFilterConfiguration(SdkBaseModel):
    metadata_attributes: list[MetadataAttributeSchema] = Field(alias="metadataAttributes")
    """A list of metadata attribute schemas that define the structure and properties of metadata fields used for
    implicit filtering. Each attribute defines a key, type, and optional description."""

    model_arn: str = Field(alias="modelArn")
    """The Amazon Resource Name (ARN) of the foundation model used for implicit filtering. This model processes the
    query to extract relevant filtering criteria."""


class ImplicitFilterConfigurationDict(TypedDict):
    metadata_attributes: list[MetadataAttributeSchemaDict]
    model_arn: str
