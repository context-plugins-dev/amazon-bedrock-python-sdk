from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TeacherModelConfig(SdkBaseModel):
    teacher_model_identifier: str = Field(alias="teacherModelIdentifier")
    """The identifier of the teacher model."""

    max_response_length_for_inference: Optional[int] = Field(default=UNSET, alias="maxResponseLengthForInference")
    """The maximum number of tokens requested when the customization job invokes the teacher model."""


class TeacherModelConfigDict(TypedDict):
    teacher_model_identifier: str
    max_response_length_for_inference: NotRequired[int]
