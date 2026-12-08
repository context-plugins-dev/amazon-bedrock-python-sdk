from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteFlowAliasResponse(SdkBaseModel):
    flow_id: str = Field(alias="flowId")
    """The unique identifier of the flow that the alias belongs to."""

    id: str
    """The unique identifier of the flow."""


class DeleteFlowAliasResponseDict(TypedDict):
    flow_id: str
    id: str
