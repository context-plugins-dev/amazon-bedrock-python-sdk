from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_processing_details import DataProcessingDetails, DataProcessingDetailsDict
from .training_details import TrainingDetails, TrainingDetailsDict
from .validation_details import ValidationDetails, ValidationDetailsDict


class StatusDetails(SdkBaseModel):
    validation_details: Optional[ValidationDetails] = Field(default=UNSET, alias="validationDetails")
    data_processing_details: Optional[DataProcessingDetails] = Field(default=UNSET, alias="dataProcessingDetails")
    training_details: Optional[TrainingDetails] = Field(default=UNSET, alias="trainingDetails")


class StatusDetailsDict(TypedDict):
    validation_details: NotRequired[ValidationDetailsDict]
    data_processing_details: NotRequired[DataProcessingDetailsDict]
    training_details: NotRequired[TrainingDetailsDict]
