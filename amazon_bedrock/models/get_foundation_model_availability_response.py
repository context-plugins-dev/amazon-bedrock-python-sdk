from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .agreement_availability import AgreementAvailability, AgreementAvailabilityDict
from .enums.authorization_status import AuthorizationStatusOrStr
from .enums.entitlement_availability import EntitlementAvailabilityOrStr
from .enums.region_availability import RegionAvailabilityOrStr


class GetFoundationModelAvailabilityResponse(SdkBaseModel):
    model_id: str = Field(alias="modelId")
    """The model Id of the foundation model."""

    agreement_availability: AgreementAvailability = Field(alias="agreementAvailability")
    authorization_status: AuthorizationStatusOrStr = Field(alias="authorizationStatus")
    """Authorization status."""

    entitlement_availability: EntitlementAvailabilityOrStr = Field(alias="entitlementAvailability")
    """Entitlement availability."""

    region_availability: RegionAvailabilityOrStr = Field(alias="regionAvailability")
    """Region availability."""


class GetFoundationModelAvailabilityResponseDict(TypedDict):
    model_id: str
    agreement_availability: AgreementAvailabilityDict
    authorization_status: AuthorizationStatusOrStr
    entitlement_availability: EntitlementAvailabilityOrStr
    region_availability: RegionAvailabilityOrStr
