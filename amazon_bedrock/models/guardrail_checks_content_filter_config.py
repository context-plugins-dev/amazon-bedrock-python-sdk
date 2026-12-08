from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .guardrail_checks_content_filter_category_config import (
    GuardrailChecksContentFilterCategoryConfig,
    GuardrailChecksContentFilterCategoryConfigDict,
)


class GuardrailChecksContentFilterConfig(SdkBaseModel):
    categories: list[GuardrailChecksContentFilterCategoryConfig]
    """The content filter categories to evaluate."""


class GuardrailChecksContentFilterConfigDict(TypedDict):
    categories: list[GuardrailChecksContentFilterCategoryConfigDict]
