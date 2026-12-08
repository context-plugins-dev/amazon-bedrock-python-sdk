from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UntagResourceAmazonBedrockOperationsApiPostErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UntagResourceAmazonBedrockOperationsApiPostError:
    def map(self, status_code: int, content: bytes) -> UntagResourceAmazonBedrockOperationsApiPostErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


untag_resource_amazon_bedrock_operations_api_post_error_mapper: Final[
    ErrorMapper[UntagResourceAmazonBedrockOperationsApiPostErrorBody]
] = _UntagResourceAmazonBedrockOperationsApiPostError()
