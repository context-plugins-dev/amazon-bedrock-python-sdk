from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.status_delete_code_interpreter_response import StatusDeleteCodeInterpreterResponseOrStr


class DeleteCodeInterpreterResponse(SdkBaseModel):
    code_interpreter_id: str = Field(alias="codeInterpreterId")
    """The unique identifier of the deleted code interpreter."""

    status: StatusDeleteCodeInterpreterResponseOrStr
    """The current status of the code interpreter deletion."""

    last_updated_at: RFC3339DateTime = Field(alias="lastUpdatedAt")
    """The timestamp when the code interpreter was last updated."""


class DeleteCodeInterpreterResponseDict(TypedDict):
    code_interpreter_id: str
    status: StatusDeleteCodeInterpreterResponseOrStr
    last_updated_at: RFC3339DateTime
