from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.category_amazon_bedrock_operations_api import CategoryAmazonBedrockOperationsApiOrStr


class GuardrailChecksContentFilterCategoryConfig(SdkBaseModel):
    category: CategoryAmazonBedrockOperationsApiOrStr
    """The content filter category to evaluate."""


class GuardrailChecksContentFilterCategoryConfigDict(TypedDict):
    category: CategoryAmazonBedrockOperationsApiOrStr
