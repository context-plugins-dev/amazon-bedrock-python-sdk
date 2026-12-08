from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.reasoning_effort import ReasoningEffortOrStr


class RftHyperParameters(SdkBaseModel):
    epoch_count: Optional[int] = Field(default=UNSET, alias="epochCount")
    """Number of training epochs to run during reinforcement fine-tuning. Higher values may improve performance but
    increase training time."""

    batch_size: Optional[int] = Field(default=UNSET, alias="batchSize")
    """Number of training samples processed in each batch during reinforcement fine-tuning (RFT) training. Larger
    batches may improve training stability."""

    learning_rate: Optional[float] = Field(default=UNSET, alias="learningRate")
    """Learning rate for the reinforcement fine-tuning. Controls how quickly the model adapts to reward signals."""

    max_prompt_length: Optional[int] = Field(default=UNSET, alias="maxPromptLength")
    """Maximum length of input prompts during RFT training, measured in tokens. Longer prompts allow more context but
    increase memory usage and training-time."""

    training_sample_per_prompt: Optional[int] = Field(default=UNSET, alias="trainingSamplePerPrompt")
    """Number of response samples generated per prompt during RFT training. More samples provide better reward signal
    estimation."""

    inference_max_tokens: Optional[int] = Field(default=UNSET, alias="inferenceMaxTokens")
    """Maximum number of tokens the model can generate in response to each prompt during RFT training."""

    reasoning_effort: Optional[ReasoningEffortOrStr] = Field(default=UNSET, alias="reasoningEffort")
    """Level of reasoning effort applied during RFT training. Higher values may improve response quality but increase
    training time."""

    eval_interval: Optional[int] = Field(default=UNSET, alias="evalInterval")
    """Interval between evaluation runs during RFT training, measured in training steps. More frequent evaluation
    provides better monitoring."""


class RftHyperParametersDict(TypedDict):
    epoch_count: NotRequired[int]
    batch_size: NotRequired[int]
    learning_rate: NotRequired[float]
    max_prompt_length: NotRequired[int]
    training_sample_per_prompt: NotRequired[int]
    inference_max_tokens: NotRequired[int]
    reasoning_effort: NotRequired[ReasoningEffortOrStr]
    eval_interval: NotRequired[int]
