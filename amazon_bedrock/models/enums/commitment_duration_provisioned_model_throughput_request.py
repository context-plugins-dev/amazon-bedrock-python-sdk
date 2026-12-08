from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CommitmentDurationProvisionedModelThroughputRequest(str, Enum):
    """The commitment duration requested for the Provisioned Throughput. Billing occurs hourly and is discounted for
    longer commitment terms. To request a no-commit Provisioned Throughput, omit this field. Custom models support all
    levels of commitment. To see which base models support no commitment, see Supported regions and models for
    Provisioned Throughput in the Amazon Bedrock User Guide"""

    ONE_MONTH = "OneMonth"
    SIX_MONTHS = "SixMonths"

    __str__ = str.__str__


CommitmentDurationProvisionedModelThroughputRequestOrStr: TypeAlias = Annotated[
    CommitmentDurationProvisionedModelThroughputRequest | str,
    open_enum_validator(CommitmentDurationProvisionedModelThroughputRequest),
]
