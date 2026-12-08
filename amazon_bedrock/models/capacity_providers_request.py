from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .compute_configuration import ComputeConfiguration, ComputeConfigurationDict
from .permissions_configuration import PermissionsConfiguration, PermissionsConfigurationDict


class CapacityProvidersRequest(SdkBaseModel):
    name: str
    """The name of the capacity provider. The name must be unique within your account."""

    description: Optional[str] = UNSET
    """An optional description of the capacity provider. If you don't specify a description, the service creates the
    capacity provider without one."""

    permissions_configuration: PermissionsConfiguration = Field(alias="permissionsConfiguration")
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If you don't
    specify this field, a value is randomly generated for you. If this token matches a previous request, the service
    ignores the request, but doesn't return an error. For more information, see Ensuring idempotency."""

    tags: Optional[dict[str, str]] = UNSET
    """A map of tag keys and values to associate with the capacity provider. If you don't specify tags, the capacity
    provider is created with no tags."""

    compute_configuration: ComputeConfiguration = Field(alias="computeConfiguration")
    """Exactly one member is set."""


class CapacityProvidersRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    permissions_configuration: PermissionsConfigurationDict
    client_token: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    compute_configuration: ComputeConfigurationDict
