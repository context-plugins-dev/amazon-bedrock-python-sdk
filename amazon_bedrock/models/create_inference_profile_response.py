from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_amazon_bedrock_inference_profiles_api import StatusAmazonBedrockInferenceProfilesApiOrStr


class CreateInferenceProfileResponse(SdkBaseModel):
    inference_profile_arn: str = Field(alias="inferenceProfileArn")
    """The ARN of the inference profile that you created."""

    status: Optional[StatusAmazonBedrockInferenceProfilesApiOrStr] = UNSET
    """The status of the inference profile. ACTIVE means that the inference profile is ready to be used."""


class CreateInferenceProfileResponseDict(TypedDict):
    inference_profile_arn: str
    status: NotRequired[StatusAmazonBedrockInferenceProfilesApiOrStr]
