from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.volume_type import VolumeTypeOrStr


class RootVolumeConfiguration(SdkBaseModel):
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

    free_space_gi_b: Optional[int] = Field(default=UNSET, alias="freeSpaceGiB")
    """The free space guaranteed on the root volume, in GiB. AgentCore adds the operating system overhead on top of this
    value. The default is 8 GiB."""


class RootVolumeConfigurationDict(TypedDict):
    volume_type: NotRequired[VolumeTypeOrStr]
    iops: NotRequired[int]
    throughput: NotRequired[int]
    encrypted: NotRequired[bool]
    kms_key_id: NotRequired[str]
    free_space_gi_b: NotRequired[int]
