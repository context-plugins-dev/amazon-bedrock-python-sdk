from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CategoryAmazonBedrockEvaluationsApi(str, Enum):
    """The failure category classification for this signal."""

    EXECUTION_ERROR_CATEGORY_AUTHENTICATION = "execution-error-category-authentication"
    EXECUTION_ERROR_CATEGORY_RESOURCE_NOT_FOUND = "execution-error-category-resource-not-found"
    EXECUTION_ERROR_CATEGORY_SERVICE_ERRORS = "execution-error-category-service-errors"
    EXECUTION_ERROR_CATEGORY_RATE_LIMITING = "execution-error-category-rate-limiting"
    EXECUTION_ERROR_CATEGORY_FORMATTING = "execution-error-category-formatting"
    EXECUTION_ERROR_CATEGORY_TIMEOUT = "execution-error-category-timeout"
    EXECUTION_ERROR_CATEGORY_RESOURCE_EXHAUSTION = "execution-error-category-resource-exhaustion"
    EXECUTION_ERROR_CATEGORY_ENVIRONMENT = "execution-error-category-environment"
    EXECUTION_ERROR_CATEGORY_TOOL_SCHEMA = "execution-error-category-tool-schema"
    TASK_INSTRUCTION_CATEGORY_NON_COMPLIANCE = "task-instruction-category-non-compliance"
    TASK_INSTRUCTION_CATEGORY_PROBLEM_ID = "task-instruction-category-problem-id"
    INCORRECT_ACTIONS_CATEGORY_TOOL_SELECTION = "incorrect-actions-category-tool-selection"
    INCORRECT_ACTIONS_CATEGORY_POOR_INFORMATION_RETRIEVAL = "incorrect-actions-category-poor-information-retrieval"
    INCORRECT_ACTIONS_CATEGORY_CLARIFICATION = "incorrect-actions-category-clarification"
    INCORRECT_ACTIONS_CATEGORY_INAPPROPRIATE_INFO_REQUEST = "incorrect-actions-category-inappropriate-info-request"
    CONTEXT_HANDLING_ERROR_CATEGORY_CONTEXT_HANDLING_FAILURES = "context-handling-error-category-context-handling-failures"
    HALLUCINATION_CATEGORY_HALL_CAPABILITIES = "hallucination-category-hall-capabilities"
    HALLUCINATION_CATEGORY_HALL_MISUNDERSTAND = "hallucination-category-hall-misunderstand"
    HALLUCINATION_CATEGORY_HALL_USAGE = "hallucination-category-hall-usage"
    HALLUCINATION_CATEGORY_HALL_HISTORY = "hallucination-category-hall-history"
    HALLUCINATION_CATEGORY_HALL_PARAMS = "hallucination-category-hall-params"
    HALLUCINATION_CATEGORY_FABRICATE_TOOL_OUTPUTS = "hallucination-category-fabricate-tool-outputs"
    REPETITIVE_BEHAVIOR_CATEGORY_REPETITION_TOOL = "repetitive-behavior-category-repetition-tool"
    REPETITIVE_BEHAVIOR_CATEGORY_REPETITION_INFO = "repetitive-behavior-category-repetition-info"
    REPETITIVE_BEHAVIOR_CATEGORY_STEP_REPETITION = "repetitive-behavior-category-step-repetition"
    ORCHESTRATION_RELATED_ERRORS_CATEGORY_REASONING_MISMATCH = "orchestration-related-errors-category-reasoning-mismatch"
    ORCHESTRATION_RELATED_ERRORS_CATEGORY_GOAL_DEVIATION = "orchestration-related-errors-category-goal-deviation"
    ORCHESTRATION_RELATED_ERRORS_CATEGORY_PREMATURE_TERMINATION = "orchestration-related-errors-category-premature-termination"
    ORCHESTRATION_RELATED_ERRORS_CATEGORY_UNAWARE_TERMINATION = "orchestration-related-errors-category-unaware-termination"
    LLM_OUTPUT_CATEGORY_NONSENSICAL = "llm-output-category-nonsensical"
    CONFIGURATION_MISMATCH_CATEGORY_TOOL_DEFINITION = "configuration-mismatch-category-tool-definition"
    CODING_USE_CASE_SPECIFIC_FAILURE_TYPES_CATEGORY_EDGE_CASE_OVERSIGHTS = "coding-use-case-specific-failure-types-category-edge-case-oversights"
    CODING_USE_CASE_SPECIFIC_FAILURE_TYPES_CATEGORY_DEPENDENCY_ISSUES = "coding-use-case-specific-failure-types-category-dependency-issues"
    OTHER = "other"

    __str__ = str.__str__


CategoryAmazonBedrockEvaluationsApiOrStr: TypeAlias = Annotated[
    CategoryAmazonBedrockEvaluationsApi | str, open_enum_validator(CategoryAmazonBedrockEvaluationsApi)
]
