from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_retrieval_result_location import TypeRetrievalResultLocationOrStr
from .retrieval_result_confluence_location import (
    RetrievalResultConfluenceLocation,
    RetrievalResultConfluenceLocationDict,
)
from .retrieval_result_custom_document_location import (
    RetrievalResultCustomDocumentLocation,
    RetrievalResultCustomDocumentLocationDict,
)
from .retrieval_result_google_drive_location import (
    RetrievalResultGoogleDriveLocation,
    RetrievalResultGoogleDriveLocationDict,
)
from .retrieval_result_kendra_document_location import (
    RetrievalResultKendraDocumentLocation,
    RetrievalResultKendraDocumentLocationDict,
)
from .retrieval_result_one_drive_location import RetrievalResultOneDriveLocation, RetrievalResultOneDriveLocationDict
from .retrieval_result_s3_location import RetrievalResultS3Location, RetrievalResultS3LocationDict
from .retrieval_result_salesforce_location import (
    RetrievalResultSalesforceLocation,
    RetrievalResultSalesforceLocationDict,
)
from .retrieval_result_share_point_location import (
    RetrievalResultSharePointLocation,
    RetrievalResultSharePointLocationDict,
)
from .retrieval_result_sql_location import RetrievalResultSqlLocation, RetrievalResultSqlLocationDict
from .retrieval_result_web_location import RetrievalResultWebLocation, RetrievalResultWebLocationDict


class RetrievalResultLocation(SdkBaseModel):
    type_: TypeRetrievalResultLocationOrStr = Field(alias="type")
    """The type of data source location."""

    s3_location: Optional[RetrievalResultS3Location] = Field(default=UNSET, alias="s3Location")
    web_location: Optional[RetrievalResultWebLocation] = Field(default=UNSET, alias="webLocation")
    confluence_location: Optional[RetrievalResultConfluenceLocation] = Field(default=UNSET, alias="confluenceLocation")
    salesforce_location: Optional[RetrievalResultSalesforceLocation] = Field(default=UNSET, alias="salesforceLocation")
    share_point_location: Optional[RetrievalResultSharePointLocation] = Field(default=UNSET, alias="sharePointLocation")
    custom_document_location: Optional[RetrievalResultCustomDocumentLocation] = Field(
        default=UNSET, alias="customDocumentLocation"
    )
    kendra_document_location: Optional[RetrievalResultKendraDocumentLocation] = Field(
        default=UNSET, alias="kendraDocumentLocation"
    )
    sql_location: Optional[RetrievalResultSqlLocation] = Field(default=UNSET, alias="sqlLocation")
    one_drive_location: Optional[RetrievalResultOneDriveLocation] = Field(default=UNSET, alias="oneDriveLocation")
    google_drive_location: Optional[RetrievalResultGoogleDriveLocation] = Field(
        default=UNSET, alias="googleDriveLocation"
    )


class RetrievalResultLocationDict(TypedDict):
    type_: TypeRetrievalResultLocationOrStr
    s3_location: NotRequired[RetrievalResultS3LocationDict]
    web_location: NotRequired[RetrievalResultWebLocationDict]
    confluence_location: NotRequired[RetrievalResultConfluenceLocationDict]
    salesforce_location: NotRequired[RetrievalResultSalesforceLocationDict]
    share_point_location: NotRequired[RetrievalResultSharePointLocationDict]
    custom_document_location: NotRequired[RetrievalResultCustomDocumentLocationDict]
    kendra_document_location: NotRequired[RetrievalResultKendraDocumentLocationDict]
    sql_location: NotRequired[RetrievalResultSqlLocationDict]
    one_drive_location: NotRequired[RetrievalResultOneDriveLocationDict]
    google_drive_location: NotRequired[RetrievalResultGoogleDriveLocationDict]
