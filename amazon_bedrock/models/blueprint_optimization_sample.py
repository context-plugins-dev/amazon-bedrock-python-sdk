from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .s3_object import S3Object, S3ObjectDict


class BlueprintOptimizationSample(SdkBaseModel):
    asset_s3_object: S3Object = Field(alias="assetS3Object")
    ground_truth_s3_object: S3Object = Field(alias="groundTruthS3Object")


class BlueprintOptimizationSampleDict(TypedDict):
    asset_s3_object: S3ObjectDict
    ground_truth_s3_object: S3ObjectDict
