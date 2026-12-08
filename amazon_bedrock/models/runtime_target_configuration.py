from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .http_api_schema_configuration import HttpApiSchemaConfiguration, HttpApiSchemaConfigurationDict


class RuntimeTargetConfiguration(SdkBaseModel):
    arn: str
    """The Amazon Resource Name (ARN) of the AgentCore Runtime to route requests to."""

    qualifier: Optional[str] = UNSET
    """The qualifier for the agent runtime, used to target a specific endpoint version. If not specified, the default
    endpoint is used."""

    schema_value: Optional[HttpApiSchemaConfiguration] = Field(default=UNSET, alias="schema")


class RuntimeTargetConfigurationDict(TypedDict):
    arn: str
    qualifier: NotRequired[str]
    schema_value: NotRequired[HttpApiSchemaConfigurationDict]
