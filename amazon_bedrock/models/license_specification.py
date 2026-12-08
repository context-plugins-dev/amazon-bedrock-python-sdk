from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class LicenseSpecification(SdkBaseModel):
    license_configuration_arn: str = Field(alias="licenseConfigurationArn")
    """The Amazon Resource Name (ARN) of the license configuration."""


class LicenseSpecificationDict(TypedDict):
    license_configuration_arn: str
