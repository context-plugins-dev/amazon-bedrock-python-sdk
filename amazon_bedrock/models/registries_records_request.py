from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .descriptors import Descriptors, DescriptorsDict
from .enums.descriptor_type_registries_records_request import DescriptorTypeRegistriesRecordsRequestOrStr
from .enums.synchronization_type_registries_records_request import SynchronizationTypeRegistriesRecordsRequestOrStr
from .synchronization_configuration import SynchronizationConfiguration, SynchronizationConfigurationDict


class RegistriesRecordsRequest(SdkBaseModel):
    name: str
    """The name of the registry record."""

    description: Optional[str] = UNSET
    """A description of the registry record."""

    descriptor_type: DescriptorTypeRegistriesRecordsRequestOrStr = Field(alias="descriptorType")
    """The descriptor type of the registry record. MCP - Model Context Protocol descriptor for MCP-compatible servers
    and tools. A2A - Agent-to-Agent protocol descriptor. CUSTOM - Custom descriptor type for resources such as APIs,
    Lambda functions, or servers not conforming to a standard protocol. AGENT_SKILLS - Agent skills descriptor for
    defining agent skill definitions."""

    descriptors: Optional[Descriptors] = UNSET
    record_version: Optional[str] = Field(default=UNSET, alias="recordVersion")
    """The version of the registry record. Use this to track different versions of the record's content."""

    synchronization_type: Optional[SynchronizationTypeRegistriesRecordsRequestOrStr] = Field(
        default=UNSET, alias="synchronizationType"
    )
    """The type of synchronization to use for keeping the record metadata up to date from an external source. Possible
    values include FROM_URL and NONE."""

    synchronization_configuration: Optional[SynchronizationConfiguration] = Field(
        default=UNSET, alias="synchronizationConfiguration"
    )
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If you don't
    specify this field, a value is randomly generated for you. If this token matches a previous request, the service
    ignores the request, but doesn't return an error. For more information, see Ensuring idempotency."""


class RegistriesRecordsRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    descriptor_type: DescriptorTypeRegistriesRecordsRequestOrStr
    descriptors: NotRequired[DescriptorsDict]
    record_version: NotRequired[str]
    synchronization_type: NotRequired[SynchronizationTypeRegistriesRecordsRequestOrStr]
    synchronization_configuration: NotRequired[SynchronizationConfigurationDict]
    client_token: NotRequired[str]
