from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .text_to_sql_configuration import TextToSqlConfiguration, TextToSqlConfigurationDict


class TransformationConfiguration(SdkBaseModel):
    mode: Literal["TEXT_TO_SQL"] = "TEXT_TO_SQL"
    """The mode of the transformation."""

    text_to_sql_configuration: Optional[TextToSqlConfiguration] = Field(default=UNSET, alias="textToSqlConfiguration")


class TransformationConfigurationDict(TypedDict):
    mode: Literal["TEXT_TO_SQL"]
    text_to_sql_configuration: NotRequired[TextToSqlConfigurationDict]
