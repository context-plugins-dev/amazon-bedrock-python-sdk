from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_parameter import ApiParameter, ApiParameterDict
from .api_request_body import ApiRequestBody, ApiRequestBodyDict
from .enums.action_invocation_type import ActionInvocationTypeOrStr


class ApiInvocationInput(SdkBaseModel):
    action_group: str = Field(alias="actionGroup")
    """The action group that the API operation belongs to."""

    http_method: Optional[str] = Field(default=UNSET, alias="httpMethod")
    """The HTTP method of the API operation."""

    api_path: Optional[str] = Field(default=UNSET, alias="apiPath")
    """The path to the API operation."""

    parameters: Optional[list[ApiParameter]] = UNSET
    """The parameters to provide for the API request, as the agent elicited from the user."""

    request_body: Optional[ApiRequestBody] = Field(default=UNSET, alias="requestBody")
    action_invocation_type: Optional[ActionInvocationTypeOrStr] = Field(default=UNSET, alias="actionInvocationType")
    """Contains information about the API operation to invoke."""

    agent_id: Optional[str] = Field(default=UNSET, alias="agentId")
    """The agent's ID."""

    collaborator_name: Optional[str] = Field(default=UNSET, alias="collaboratorName")
    """The agent collaborator's name."""


class ApiInvocationInputDict(TypedDict):
    action_group: str
    http_method: NotRequired[str]
    api_path: NotRequired[str]
    parameters: NotRequired[list[ApiParameterDict]]
    request_body: NotRequired[ApiRequestBodyDict]
    action_invocation_type: NotRequired[ActionInvocationTypeOrStr]
    agent_id: NotRequired[str]
    collaborator_name: NotRequired[str]
