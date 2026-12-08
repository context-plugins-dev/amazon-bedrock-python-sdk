from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_result_model import ApiResultModel, ApiResultModelDict
from .function_result import FunctionResult, FunctionResultDict


class InvocationResultMember(SdkBaseModel):
    """Exactly one member is set."""

    api_result: Optional[ApiResultModel] = Field(default=UNSET, alias="apiResult")
    function_result: Optional[FunctionResult] = Field(default=UNSET, alias="functionResult")


class InvocationResultMemberDict(TypedDict):
    api_result: NotRequired[ApiResultModelDict]
    function_result: NotRequired[FunctionResultDict]
