from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_identifier import S3Identifier, S3IdentifierDict


class ApiSchema(SdkBaseModel):
    """Exactly one member is set."""

    s3: Optional[S3Identifier] = UNSET
    payload: Optional[str] = UNSET
    """The JSON or YAML-formatted payload defining the OpenAPI schema for the action group. For more information, see
    Action group OpenAPI schemas."""


class ApiSchemaDict(TypedDict):
    s3: NotRequired[S3IdentifierDict]
    payload: NotRequired[str]
