from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .redshift_configuration import RedshiftConfiguration, RedshiftConfigurationDict


class SqlKnowledgeBaseConfiguration(SdkBaseModel):
    type_: Literal["REDSHIFT"] = Field(default="REDSHIFT", alias="type")
    """The type of SQL database to connect to the knowledge base."""

    redshift_configuration: Optional[RedshiftConfiguration] = Field(default=UNSET, alias="redshiftConfiguration")


class SqlKnowledgeBaseConfigurationDict(TypedDict):
    type_: Literal["REDSHIFT"]
    redshift_configuration: NotRequired[RedshiftConfigurationDict]
