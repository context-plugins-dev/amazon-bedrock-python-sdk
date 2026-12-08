from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.level_evaluators_create_request import LevelEvaluatorsCreateRequestOrStr
from .evaluator_config import EvaluatorConfig, EvaluatorConfigDict


class EvaluatorsCreateRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If you don't
    specify this field, a value is randomly generated for you. If this token matches a previous request, the service
    ignores the request, but doesn't return an error. For more information, see Ensuring idempotency."""

    evaluator_name: str = Field(alias="evaluatorName")
    """The name of the evaluator. Must be unique within your account."""

    description: Optional[str] = UNSET
    """The description of the evaluator that explains its purpose and evaluation criteria."""

    evaluator_config: EvaluatorConfig = Field(alias="evaluatorConfig")
    """Exactly one member is set."""

    level: LevelEvaluatorsCreateRequestOrStr
    """The evaluation level that determines the scope of evaluation. Valid values are TOOL_CALL for individual tool
    invocations, TRACE for single request-response interactions, or SESSION for entire conversation sessions."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="kmsKeyArn")
    """The Amazon Resource Name (ARN) of a customer managed KMS key to use for encrypting sensitive evaluator data,
    including instructions and rating scale. If you don't specify a KMS key, the evaluator data is encrypted with an
    Amazon Web Services owned key. Only symmetric encryption KMS keys are supported. For more information, see
    Encryption at rest for AgentCore Evaluations."""

    tags: Optional[dict[str, str]] = UNSET
    """A map of tag keys and values to assign to an AgentCore Evaluator. Tags enable you to categorize your resources in
    different ways, for example, by purpose, owner, or environment."""


class EvaluatorsCreateRequestDict(TypedDict):
    client_token: NotRequired[str]
    evaluator_name: str
    description: NotRequired[str]
    evaluator_config: EvaluatorConfigDict
    level: LevelEvaluatorsCreateRequestOrStr
    kms_key_arn: NotRequired[str]
    tags: NotRequired[dict[str, str]]
