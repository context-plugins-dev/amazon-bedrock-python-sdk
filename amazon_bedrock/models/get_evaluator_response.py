from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.evaluator_type_get_evaluator_response import EvaluatorTypeGetEvaluatorResponseOrStr
from .enums.level import LevelOrStr
from .enums.provider import ProviderOrStr
from .enums.status_amazon_bedrock_evaluators_api import StatusAmazonBedrockEvaluatorsApiOrStr
from .evaluator_config import EvaluatorConfig, EvaluatorConfigDict


class GetEvaluatorResponse(SdkBaseModel):
    evaluator_arn: str = Field(alias="evaluatorArn")
    """The Amazon Resource Name (ARN) of the evaluator."""

    evaluator_id: str = Field(alias="evaluatorId")
    """The unique identifier of the evaluator."""

    evaluator_name: str = Field(alias="evaluatorName")
    """The name of the evaluator."""

    description: Optional[str] = UNSET
    """The description of the evaluator."""

    evaluator_config: EvaluatorConfig = Field(alias="evaluatorConfig")
    """Exactly one member is set."""

    evaluator_type: Optional[EvaluatorTypeGetEvaluatorResponseOrStr] = Field(default=UNSET, alias="evaluatorType")
    """The kind of evaluator resource. Valid values: Builtin – An Amazon Web Services-managed global evaluator.
    ThirdParty – An Amazon Web Services-managed global evaluator from a third-party provider. Custom – A
    customer-created evaluator. CustomCode – A customer-created code-based evaluator. CustomDerived – A customer-created
    evaluator derived from an existing base evaluator."""

    provider: Optional[ProviderOrStr] = UNSET
    """The source of the evaluator's logic: Amazon Web Services, a third-party library, or you."""

    level: LevelOrStr
    """The evaluation level (TOOL_CALL, TRACE, or SESSION) that determines the scope of evaluation."""

    status: StatusAmazonBedrockEvaluatorsApiOrStr
    """The current status of the evaluator."""

    created_at: str = Field(alias="createdAt")
    """The timestamp when the evaluator was created."""

    updated_at: str = Field(alias="updatedAt")
    """The timestamp when the evaluator was last updated."""

    locked_for_modification: Optional[bool] = Field(default=UNSET, alias="lockedForModification")
    """Whether the evaluator is locked for modification due to being referenced by active online evaluation
    configurations."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="kmsKeyArn")
    """The Amazon Resource Name (ARN) of the customer managed KMS key used to encrypt the evaluator's sensitive data.
    This field is only present for evaluators encrypted with a customer managed key."""


class GetEvaluatorResponseDict(TypedDict):
    evaluator_arn: str
    evaluator_id: str
    evaluator_name: str
    description: NotRequired[str]
    evaluator_config: EvaluatorConfigDict
    evaluator_type: NotRequired[EvaluatorTypeGetEvaluatorResponseOrStr]
    provider: NotRequired[ProviderOrStr]
    level: LevelOrStr
    status: StatusAmazonBedrockEvaluatorsApiOrStr
    created_at: str
    updated_at: str
    locked_for_modification: NotRequired[bool]
    kms_key_arn: NotRequired[str]
