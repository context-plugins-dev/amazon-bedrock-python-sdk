from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.volume_type import VolumeTypeOrStr


class EbsVolumeConfiguration(SdkBaseModel):
    name: str
    """The logical name of the volume. Use this name to reference the volume when you mount it into an agent runtime."""

    size_gi_b: int = Field(alias="sizeGiB")
    """The size of the volume, in GiB."""

    volume_type: Optional[VolumeTypeOrStr] = Field(default=UNSET, alias="volumeType")
    """The Amazon EBS volume type. If you do not specify a type, the default is gp3."""

    iops: Optional[int] = UNSET
    """The number of IOPS to provision. Valid only for gp3, io1, and io2 volumes."""

    throughput: Optional[int] = UNSET
    """The throughput, in MiB/s. Valid only for gp3 volumes."""

    encrypted: Optional[bool] = UNSET
    """Specifies whether to encrypt the volume. If true, the service encrypts the volume with the KMS key that you
    specify in kmsKeyId, or the default KMS key for Amazon EBS if you do not specify one. The default is true."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="kmsKeyId")
    """The identifier of the KMS key to use for encryption."""

    snapshot_id: Optional[str] = Field(default=UNSET, alias="snapshotId")
    """An optional Amazon EBS snapshot ID. If provided, the volume is initialized from this snapshot the first time it
    is created. On subsequent restarts, the existing volume is used and the snapshot is ignored."""


class EbsVolumeConfigurationDict(TypedDict):
    name: str
    size_gi_b: int
    volume_type: NotRequired[VolumeTypeOrStr]
    iops: NotRequired[int]
    throughput: NotRequired[int]
    encrypted: NotRequired[bool]
    kms_key_id: NotRequired[str]
    snapshot_id: NotRequired[str]
