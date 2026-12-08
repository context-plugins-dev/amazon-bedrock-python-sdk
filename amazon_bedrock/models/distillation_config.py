from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .teacher_model_config import TeacherModelConfig, TeacherModelConfigDict


class DistillationConfig(SdkBaseModel):
    teacher_model_config: TeacherModelConfig = Field(alias="teacherModelConfig")


class DistillationConfigDict(TypedDict):
    teacher_model_config: TeacherModelConfigDict
