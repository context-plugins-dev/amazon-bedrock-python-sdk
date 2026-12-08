from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .invocation_step import InvocationStep, InvocationStepDict


class GetInvocationStepResponse(SdkBaseModel):
    invocation_step: InvocationStep = Field(alias="invocationStep")


class GetInvocationStepResponseDict(TypedDict):
    invocation_step: InvocationStepDict
