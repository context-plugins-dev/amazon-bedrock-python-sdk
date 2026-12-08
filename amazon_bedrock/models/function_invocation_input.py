from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action_invocation_type_function_invocation_input import ActionInvocationTypeFunctionInvocationInputOrStr
from .function_parameter import FunctionParameter, FunctionParameterDict


class FunctionInvocationInput(SdkBaseModel):
    action_group: str = Field(alias="actionGroup")
    """The action group that the function belongs to."""

    parameters: Optional[list[FunctionParameter]] = UNSET
    """A list of parameters of the function."""

    function: Optional[str] = UNSET
    """The name of the function."""

    action_invocation_type: Optional[ActionInvocationTypeFunctionInvocationInputOrStr] = Field(
        default=UNSET, alias="actionInvocationType"
    )
    """Contains information about the function to invoke,"""

    agent_id: Optional[str] = Field(default=UNSET, alias="agentId")
    """The agent's ID."""

    collaborator_name: Optional[str] = Field(default=UNSET, alias="collaboratorName")
    """The collaborator's name."""


class FunctionInvocationInputDict(TypedDict):
    action_group: str
    parameters: NotRequired[list[FunctionParameterDict]]
    function: NotRequired[str]
    action_invocation_type: NotRequired[ActionInvocationTypeFunctionInvocationInputOrStr]
    agent_id: NotRequired[str]
    collaborator_name: NotRequired[str]
