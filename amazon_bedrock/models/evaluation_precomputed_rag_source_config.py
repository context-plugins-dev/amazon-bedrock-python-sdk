from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .evaluation_precomputed_retrieve_and_generate_source_config import (
    EvaluationPrecomputedRetrieveAndGenerateSourceConfig,
    EvaluationPrecomputedRetrieveAndGenerateSourceConfigDict,
)
from .evaluation_precomputed_retrieve_source_config import (
    EvaluationPrecomputedRetrieveSourceConfig,
    EvaluationPrecomputedRetrieveSourceConfigDict,
)


class EvaluationPrecomputedRagSourceConfig(SdkBaseModel):
    """Exactly one member is set."""

    retrieve_source_config: Optional[EvaluationPrecomputedRetrieveSourceConfig] = Field(
        default=UNSET, alias="retrieveSourceConfig"
    )
    retrieve_and_generate_source_config: Optional[EvaluationPrecomputedRetrieveAndGenerateSourceConfig] = Field(
        default=UNSET, alias="retrieveAndGenerateSourceConfig"
    )


class EvaluationPrecomputedRagSourceConfigDict(TypedDict):
    retrieve_source_config: NotRequired[EvaluationPrecomputedRetrieveSourceConfigDict]
    retrieve_and_generate_source_config: NotRequired[EvaluationPrecomputedRetrieveAndGenerateSourceConfigDict]
