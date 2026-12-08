from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .inference_operation_configuration import InferenceOperationConfiguration, InferenceOperationConfigurationDict
from .model_mapping import ModelMapping, ModelMappingDict


class InferenceProviderTargetConfiguration(SdkBaseModel):
    endpoint: str
    """The HTTPS endpoint of the inference provider that the gateway forwards requests to."""

    model_mapping: Optional[ModelMapping] = Field(default=UNSET, alias="modelMapping")
    operations: Optional[list[InferenceOperationConfiguration]] = UNSET
    """A list of per-operation configurations that map request paths to the models supported for each operation."""


class InferenceProviderTargetConfigurationDict(TypedDict):
    endpoint: str
    model_mapping: NotRequired[ModelMappingDict]
    operations: NotRequired[list[InferenceOperationConfigurationDict]]
