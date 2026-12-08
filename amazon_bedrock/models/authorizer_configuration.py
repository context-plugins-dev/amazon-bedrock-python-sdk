from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .custom_jwt_authorizer_configuration import CustomJwtAuthorizerConfiguration, CustomJwtAuthorizerConfigurationDict


class AuthorizerConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    custom_jwt_authorizer: Optional[CustomJwtAuthorizerConfiguration] = Field(
        default=UNSET, alias="customJWTAuthorizer"
    )


class AuthorizerConfigurationDict(TypedDict):
    custom_jwt_authorizer: NotRequired[CustomJwtAuthorizerConfigurationDict]
