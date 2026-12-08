from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.volume_type import VolumeTypeOrStr


class EphemeralEbsVolumeConfiguration(SdkBaseModel):
    volume_type: Optional[VolumeTypeOrStr] = Field(default=UNSET, alias="volumeType")
    """The Amazon EBS volume type. If you do not specify a type, the default is gp3."""

    iops: Optional[int] = UNSET
    """The number of IOPS to provision. For gp3, io1, and io2 volumes, this is the number of IOPS provisioned for the
    volume. For gp2 volumes, this sets the baseline IOPS performance. It also controls the rate at which the volume
    accumulates I/O credits for bursting. Supported values: gp3, 3,000–80,000; io1, 100–64,000; io2, 100–256,000."""

    throughput: Optional[int] = UNSET
    """The throughput to provision, in MiB/s. Valid only for gp3 volumes. Valid range: 125–2,000 MiB/s."""

    encrypted: Optional[bool] = UNSET
    """Specifies whether to encrypt the volume. Encrypted volumes can be attached only to instances that support Amazon
    EBS encryption. If you create a volume from a snapshot, you cannot specify an encryption value."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="kmsKeyId")
    """The identifier (key ID, key alias, key ARN, or alias ARN) of the customer managed KMS key to use for Amazon EBS
    encryption."""

    snapshot_id: Optional[str] = Field(default=UNSET, alias="snapshotId")
    """The ID of the snapshot."""

    volume_size: Optional[int] = Field(default=UNSET, alias="volumeSize")
    """The size of the volume, in GiB. You must specify either a snapshot ID or a volume size. Supported sizes: gp2,
    1–16,384; gp3, 1–65,536; io1, 4–16,384; io2, 4–65,536."""

    volume_initialization_rate: Optional[int] = Field(default=UNSET, alias="volumeInitializationRate")
    """The rate at which the volume is initialized after creation, in MiB/s. Supported only for volumes created from
    snapshots. Valid range: 100–300 MiB/s."""

    ebs_card_index: Optional[int] = Field(default=UNSET, alias="ebsCardIndex")
    """The index of the Amazon EBS card. Applies to instances with multiple Amazon EBS cards."""


class EphemeralEbsVolumeConfigurationDict(TypedDict):
    volume_type: NotRequired[VolumeTypeOrStr]
    iops: NotRequired[int]
    throughput: NotRequired[int]
    encrypted: NotRequired[bool]
    kms_key_id: NotRequired[str]
    snapshot_id: NotRequired[str]
    volume_size: NotRequired[int]
    volume_initialization_rate: NotRequired[int]
    ebs_card_index: NotRequired[int]
