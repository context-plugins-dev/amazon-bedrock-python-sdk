from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ImportedModelSummary(SdkBaseModel):
    model_arn: str = Field(alias="modelArn")
    """The Amazon Resource Name (ARN) of the imported model."""

    model_name: str = Field(alias="modelName")
    """Name of the imported model."""

    creation_time: RFC3339DateTime = Field(alias="creationTime")
    """Creation time of the imported model."""

    instruct_supported: Optional[bool] = Field(default=UNSET, alias="instructSupported")
    """Specifies if the imported model supports converse."""

    model_architecture: Optional[str] = Field(default=UNSET, alias="modelArchitecture")
    """The architecture of the imported model."""


class ImportedModelSummaryDict(TypedDict):
    model_arn: str
    model_name: str
    creation_time: RFC3339DateTime
    instruct_supported: NotRequired[bool]
    model_architecture: NotRequired[str]
