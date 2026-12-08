from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vpc_config import VpcConfig, VpcConfigDict


class SageMakerEndpoint(SdkBaseModel):
    initial_instance_count: int = Field(alias="initialInstanceCount")
    """The number of Amazon EC2 compute instances to deploy for initial endpoint creation."""

    instance_type: str = Field(alias="instanceType")
    """The Amazon EC2 compute instance type to deploy for hosting the model."""

    execution_role: str = Field(alias="executionRole")
    """The ARN of the IAM role that Amazon SageMaker can assume to access model artifacts and docker image for
    deployment on Amazon EC2 compute instances or for batch transform jobs."""

    kms_encryption_key: Optional[str] = Field(default=UNSET, alias="kmsEncryptionKey")
    """The Amazon Web Services KMS key that Amazon SageMaker uses to encrypt data on the storage volume attached to the
    Amazon EC2 compute instance that hosts the endpoint."""

    vpc: Optional[VpcConfig] = UNSET


class SageMakerEndpointDict(TypedDict):
    initial_instance_count: int
    instance_type: str
    execution_role: str
    kms_encryption_key: NotRequired[str]
    vpc: NotRequired[VpcConfigDict]
