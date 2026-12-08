from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.type_amazon_bedrock_inference_profiles_api import TypeAmazonBedrockInferenceProfilesApiOrStr
from .inference_profile_model import InferenceProfileModel, InferenceProfileModelDict


class GetInferenceProfileResponse(SdkBaseModel):
    inference_profile_name: str = Field(alias="inferenceProfileName")
    """The name of the inference profile."""

    description: Optional[str] = UNSET
    """The description of the inference profile."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The time at which the inference profile was created."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The time at which the inference profile was last updated."""

    inference_profile_arn: str = Field(alias="inferenceProfileArn")
    """The Amazon Resource Name (ARN) of the inference profile."""

    models: list[InferenceProfileModel]
    """A list of information about each model in the inference profile."""

    inference_profile_id: str = Field(alias="inferenceProfileId")
    """The unique identifier of the inference profile."""

    status: Literal["ACTIVE"] = "ACTIVE"
    """The status of the inference profile. ACTIVE means that the inference profile is ready to be used."""

    type_: TypeAmazonBedrockInferenceProfilesApiOrStr = Field(alias="type")
    """The type of the inference profile. The following types are possible: SYSTEM_DEFINED – The inference profile is
    defined by Amazon Bedrock. You can route inference requests across regions with these inference profiles.
    APPLICATION – The inference profile was created by a user. This type of inference profile can track metrics and
    costs when invoking the model in it. The inference profile may route requests to one or multiple regions."""


class GetInferenceProfileResponseDict(TypedDict):
    inference_profile_name: str
    description: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
    inference_profile_arn: str
    models: list[InferenceProfileModelDict]
    inference_profile_id: str
    status: Literal["ACTIVE"]
    type_: TypeAmazonBedrockInferenceProfilesApiOrStr
