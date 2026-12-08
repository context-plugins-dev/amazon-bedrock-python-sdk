from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .custom_metric_definition import CustomMetricDefinition, CustomMetricDefinitionDict


class AutomatedEvaluationCustomMetricSource(SdkBaseModel):
    """Exactly one member is set."""

    custom_metric_definition: Optional[CustomMetricDefinition] = Field(default=UNSET, alias="customMetricDefinition")


class AutomatedEvaluationCustomMetricSourceDict(TypedDict):
    custom_metric_definition: NotRequired[CustomMetricDefinitionDict]
