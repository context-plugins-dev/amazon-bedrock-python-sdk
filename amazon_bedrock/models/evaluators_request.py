from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.level_evaluators_request import LevelEvaluatorsRequestOrStr
from .evaluator_config import EvaluatorConfig, EvaluatorConfigDict


class EvaluatorsRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If you don't
    specify this field, a value is randomly generated for you. If this token matches a previous request, the service
    ignores the request, but doesn't return an error. For more information, see Ensuring idempotency."""

    description: Optional[str] = UNSET
    """The updated description of the evaluator."""

    evaluator_config: Optional[EvaluatorConfig] = Field(default=UNSET, alias="evaluatorConfig")
    """Exactly one member is set."""

    level: Optional[LevelEvaluatorsRequestOrStr] = UNSET
    """The updated evaluation level (TOOL_CALL, TRACE, or SESSION) that determines the scope of evaluation."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="kmsKeyArn")
    """The Amazon Resource Name (ARN) of a customer managed KMS key to use for encrypting sensitive evaluator data.
    Specify a new key ARN to rotate the encryption key, or specify a key ARN to add encryption to an evaluator that was
    previously created without one. When you rotate to a new key, the service decrypts the existing data with the old
    key and re-encrypts it with the new key. Only symmetric encryption KMS keys are supported. For more information, see
    Encryption at rest for AgentCore Evaluations."""


class EvaluatorsRequestDict(TypedDict):
    client_token: NotRequired[str]
    description: NotRequired[str]
    evaluator_config: NotRequired[EvaluatorConfigDict]
    level: NotRequired[LevelEvaluatorsRequestOrStr]
    kms_key_arn: NotRequired[str]
