from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PerVariantOnlineEvaluationConfig(SdkBaseModel):
    name: str
    """The name of the variant this evaluation configuration applies to."""

    online_evaluation_config_arn: str = Field(alias="onlineEvaluationConfigArn")
    """The Amazon Resource Name (ARN) of the online evaluation configuration for this variant."""


class PerVariantOnlineEvaluationConfigDict(TypedDict):
    name: str
    online_evaluation_config_arn: str
