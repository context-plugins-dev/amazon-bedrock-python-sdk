from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .endpoint_config import EndpointConfig, EndpointConfigDict
from .tag_model import TagModel, TagModelDict


class MarketplaceModelEndpointsRequest(SdkBaseModel):
    model_source_identifier: str = Field(alias="modelSourceIdentifier")
    """The ARN of the model from Amazon Bedrock Marketplace that you want to deploy to the endpoint."""

    endpoint_config: EndpointConfig = Field(alias="endpointConfig")
    """Exactly one member is set."""

    accept_eula: Optional[bool] = Field(default=UNSET, alias="acceptEula")
    """Indicates whether you accept the end-user license agreement (EULA) for the model. Set to true to accept the
    EULA."""

    endpoint_name: str = Field(alias="endpointName")
    """The name of the endpoint. This name must be unique within your Amazon Web Services account and region."""

    client_request_token: Optional[str] = Field(default=UNSET, alias="clientRequestToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. This token is
    listed as not required because Amazon Web Services SDKs automatically generate it for you and set this parameter. If
    you're not using the Amazon Web Services SDK or the CLI, you must provide this token or the action will fail."""

    tags: Optional[list[TagModel]] = UNSET
    """An array of key-value pairs to apply to the underlying Amazon SageMaker endpoint. You can use these tags to
    organize and identify your Amazon Web Services resources."""


class MarketplaceModelEndpointsRequestDict(TypedDict):
    model_source_identifier: str
    endpoint_config: EndpointConfigDict
    accept_eula: NotRequired[bool]
    endpoint_name: str
    client_request_token: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
