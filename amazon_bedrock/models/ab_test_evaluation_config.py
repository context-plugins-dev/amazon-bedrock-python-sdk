from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .per_variant_online_evaluation_config import PerVariantOnlineEvaluationConfig, PerVariantOnlineEvaluationConfigDict


class AbTestEvaluationConfig(SdkBaseModel):
    """Exactly one member is set."""

    online_evaluation_config_arn: Optional[str] = Field(default=UNSET, alias="onlineEvaluationConfigArn")
    """The Amazon Resource Name (ARN) of a single online evaluation configuration to use for both variants."""

    per_variant_online_evaluation_config: Optional[list[PerVariantOnlineEvaluationConfig]] = Field(
        default=UNSET, alias="perVariantOnlineEvaluationConfig"
    )
    """Per-variant online evaluation configurations, allowing different evaluation settings for each variant."""


class AbTestEvaluationConfigDict(TypedDict):
    online_evaluation_config_arn: NotRequired[str]
    per_variant_online_evaluation_config: NotRequired[list[PerVariantOnlineEvaluationConfigDict]]
