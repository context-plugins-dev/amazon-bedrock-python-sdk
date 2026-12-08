from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .authorizer_configuration import AuthorizerConfiguration, AuthorizerConfigurationDict


class UpdatedAuthorizerConfiguration(SdkBaseModel):
    optional_value: Optional[AuthorizerConfiguration] = Field(default=UNSET, alias="optionalValue")
    """Exactly one member is set."""


class UpdatedAuthorizerConfigurationDict(TypedDict):
    optional_value: NotRequired[AuthorizerConfigurationDict]
