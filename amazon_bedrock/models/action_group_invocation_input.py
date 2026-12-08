from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.execution_type import ExecutionTypeOrStr
from .parameter import Parameter, ParameterDict
from .request_body_model import RequestBodyModel, RequestBodyModelDict


class ActionGroupInvocationInput(SdkBaseModel):
    action_group_name: Optional[str] = Field(default=UNSET, alias="actionGroupName")
    """The name of the action group."""

    verb: Optional[str] = UNSET
    """The API method being used, based off the action group."""

    api_path: Optional[str] = Field(default=UNSET, alias="apiPath")
    """The path to the API to call, based off the action group."""

    parameters: Optional[list[Parameter]] = UNSET
    """The parameters in the Lambda input event."""

    request_body: Optional[RequestBodyModel] = Field(default=UNSET, alias="requestBody")
    function: Optional[str] = UNSET
    """The function in the action group to call."""

    execution_type: Optional[ExecutionTypeOrStr] = Field(default=UNSET, alias="executionType")
    """How fulfillment of the action is handled. For more information, see Handling fulfillment of the action."""

    invocation_id: Optional[str] = Field(default=UNSET, alias="invocationId")
    """The unique identifier of the invocation. Only returned if the executionType is RETURN_CONTROL."""


class ActionGroupInvocationInputDict(TypedDict):
    action_group_name: NotRequired[str]
    verb: NotRequired[str]
    api_path: NotRequired[str]
    parameters: NotRequired[list[ParameterDict]]
    request_body: NotRequired[RequestBodyModelDict]
    function: NotRequired[str]
    execution_type: NotRequired[ExecutionTypeOrStr]
    invocation_id: NotRequired[str]
