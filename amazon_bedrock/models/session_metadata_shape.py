from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ground_truth_source import GroundTruthSource, GroundTruthSourceDict


class SessionMetadataShape(SdkBaseModel):
    session_id: str = Field(alias="sessionId")
    """The unique identifier of the session this metadata applies to."""

    test_scenario_id: Optional[str] = Field(default=UNSET, alias="testScenarioId")
    """An optional test scenario identifier for categorizing and tracking evaluation results."""

    ground_truth: Optional[GroundTruthSource] = Field(default=UNSET, alias="groundTruth")
    """Exactly one member is set."""

    metadata: Optional[dict[str, str]] = UNSET
    """Additional key-value metadata associated with this session."""


class SessionMetadataShapeDict(TypedDict):
    session_id: str
    test_scenario_id: NotRequired[str]
    ground_truth: NotRequired[GroundTruthSourceDict]
    metadata: NotRequired[dict[str, str]]
