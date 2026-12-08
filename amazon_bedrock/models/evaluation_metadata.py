from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .session_metadata_shape import SessionMetadataShape, SessionMetadataShapeDict


class EvaluationMetadata(SdkBaseModel):
    """Exactly one member is set."""

    session_metadata: Optional[list[SessionMetadataShape]] = Field(default=UNSET, alias="sessionMetadata")
    """A list of session metadata entries containing ground truth data and test scenario identifiers for specific
    sessions."""


class EvaluationMetadataDict(TypedDict):
    session_metadata: NotRequired[list[SessionMetadataShapeDict]]
