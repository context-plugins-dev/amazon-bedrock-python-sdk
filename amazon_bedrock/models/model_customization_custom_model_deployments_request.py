from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ModelCustomizationCustomModelDeploymentsRequest(SdkBaseModel):
    model_deployment_name: str = Field(alias="modelDeploymentName")
    """The name for the custom model deployment. The name must be unique within your Amazon Web Services account and
    Region."""

    model_arn: str = Field(alias="modelArn")
    """The Amazon Resource Name (ARN) of the custom model to deploy for on-demand inference. The custom model must be in
    the Active state."""

    description: Optional[str] = UNSET
    """A description for the custom model deployment to help you identify its purpose."""

    tags: Optional[list[TagModel]] = UNSET
    """Tags to assign to the custom model deployment. You can use tags to organize and track your Amazon Web Services
    resources for cost allocation and management purposes."""

    client_request_token: Optional[str] = Field(default=UNSET, alias="clientRequestToken")
    """A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token
    matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information,
    see Ensuring idempotency."""


class ModelCustomizationCustomModelDeploymentsRequestDict(TypedDict):
    model_deployment_name: str
    model_arn: str
    description: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    client_request_token: NotRequired[str]
