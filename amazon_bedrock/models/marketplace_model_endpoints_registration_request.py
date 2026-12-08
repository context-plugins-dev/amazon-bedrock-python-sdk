from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MarketplaceModelEndpointsRegistrationRequest(SdkBaseModel):
    model_source_identifier: str = Field(alias="modelSourceIdentifier")
    """The ARN of the model from Amazon Bedrock Marketplace that is deployed on the endpoint."""


class MarketplaceModelEndpointsRegistrationRequestDict(TypedDict):
    model_source_identifier: str
