from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TagResourceAmazonBedrockOperationsApiVariantDygmknErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TagResourceAmazonBedrockOperationsApiVariantDygmknError:
    def map(self, status_code: int, content: bytes) -> TagResourceAmazonBedrockOperationsApiVariantDygmknErrorBody:
        match status_code:
            case 400 | 402 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


tag_resource_amazon_bedrock_operations_api_variant_dygmkn_error_mapper: Final[
    ErrorMapper[TagResourceAmazonBedrockOperationsApiVariantDygmknErrorBody]
] = _TagResourceAmazonBedrockOperationsApiVariantDygmknError()
