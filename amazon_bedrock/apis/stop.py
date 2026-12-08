from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_decoder,
    param,
    unwrap,
)
from ..errors.stop_advanced_prompt_optimization_job_error import (
    StopAdvancedPromptOptimizationJobErrorBody,
    stop_advanced_prompt_optimization_job_error_mapper,
)
from ..errors.stop_batch_evaluation_error import StopBatchEvaluationErrorBody, stop_batch_evaluation_error_mapper
from ..errors.stop_evaluation_job_error import StopEvaluationJobErrorBody, stop_evaluation_job_error_mapper
from ..errors.stop_flow_execution_error import StopFlowExecutionErrorBody, stop_flow_execution_error_mapper
from ..errors.stop_ingestion_job_error import StopIngestionJobErrorBody, stop_ingestion_job_error_mapper
from ..errors.stop_model_customization_job_error import (
    StopModelCustomizationJobErrorBody,
    stop_model_customization_job_error_mapper,
)
from ..errors.stop_model_invocation_job_error import (
    StopModelInvocationJobErrorBody,
    stop_model_invocation_job_error_mapper,
)
from ..models.stop_batch_evaluation_response import StopBatchEvaluationResponse
from ..models.stop_flow_execution_response import StopFlowExecutionResponse
from ..models.stop_ingestion_job_response import StopIngestionJobResponse
from ..server.server import Server


class Stop:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = StopWithRawResponse(client, server, auth)

    def stop_advanced_prompt_optimization_job(
        self, job_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Stops an advanced prompt optimization job that is in progress.

        Args:
            job_identifier: The ARN or ID of the advanced prompt optimization job to stop.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.stop_advanced_prompt_optimization_job(
                job_identifier, request_options=request_options
            ),
        )

    def stop_batch_evaluation(
        self, batch_evaluation_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> StopBatchEvaluationResponse:
        """Stops a running batch evaluation. Sessions that have already been evaluated retain their results.

        Args:
            batch_evaluation_id: The unique identifier of the batch evaluation to stop.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException UnauthorizedException ValidationException ``error`` is
                ``BedrockAgentcoreValidationException | UnauthorizedException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.stop_batch_evaluation(batch_evaluation_id, request_options=request_options)
        )

    def stop_evaluation_job(
        self, job_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Stops an evaluation job that is current being created or running.

        Args:
            job_identifier: The Amazon Resource Name (ARN) of the evaluation job you want to stop.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.stop_evaluation_job(job_identifier, request_options=request_options))

    def stop_flow_execution(
        self,
        flow_identifier: str,
        flow_alias_identifier: str,
        execution_identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StopFlowExecutionResponse:
        """Stops an Amazon Bedrock flow's execution. This operation prevents further processing of the flow and changes
        the execution status to Aborted.

        Args:
            flow_identifier: The unique identifier of the flow.
            flow_alias_identifier: The unique identifier of the flow alias used for the execution.
            execution_identifier: The unique identifier of the flow execution to stop.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadGatewayException ConflictException DependencyFailedException
                InternalServerException ResourceNotFoundException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                DependencyFailedException | ThrottlingException | BedrockAgentRuntimeInternalServerException |
                BadGatewayException | RawError``."""
        return unwrap(
            self._with_raw_response.stop_flow_execution(
                flow_identifier, flow_alias_identifier, execution_identifier, request_options=request_options
            ),
        )

    def stop_ingestion_job(
        self,
        knowledge_base_id: str,
        data_source_id: str,
        ingestion_job_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StopIngestionJobResponse:
        """Stops a currently running data ingestion job. You can send a StartIngestionJob request again to ingest the
        rest of your data when you are ready.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base for the data ingestion job you want to stop.
            data_source_id: The unique identifier of the data source for the data ingestion job you want to stop.
            ingestion_job_id: The unique identifier of the data ingestion job you want to stop.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``BedrockAgentValidationException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.stop_ingestion_job(
                knowledge_base_id, data_source_id, ingestion_job_id, request_options=request_options
            ),
        )

    def stop_model_customization_job(
        self, job_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Stops an active model customization job. For more information, see Custom models in the Amazon Bedrock User
        Guide.

        Args:
            job_identifier: Job identifier of the job to stop.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.stop_model_customization_job(job_identifier, request_options=request_options)
        )

    def stop_model_invocation_job(
        self, job_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Stops a batch inference job. You're only charged for tokens that were already processed. For more
        information, see Stop a batch inference job.

        Args:
            job_identifier: The Amazon Resource Name (ARN) of the batch inference job to stop.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.stop_model_invocation_job(job_identifier, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> StopWithRawResponse:
        return self._with_raw_response


class AsyncStop:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncStopWithRawResponse(client, server, auth)

    async def stop_advanced_prompt_optimization_job(
        self, job_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Stops an advanced prompt optimization job that is in progress.

        Args:
            job_identifier: The ARN or ID of the advanced prompt optimization job to stop.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.stop_advanced_prompt_optimization_job(
                job_identifier, request_options=request_options
            ),
        )

    async def stop_batch_evaluation(
        self, batch_evaluation_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> StopBatchEvaluationResponse:
        """Stops a running batch evaluation. Sessions that have already been evaluated retain their results.

        Args:
            batch_evaluation_id: The unique identifier of the batch evaluation to stop.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException UnauthorizedException ValidationException ``error`` is
                ``BedrockAgentcoreValidationException | UnauthorizedException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.stop_batch_evaluation(batch_evaluation_id, request_options=request_options)
        )

    async def stop_evaluation_job(
        self, job_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Stops an evaluation job that is current being created or running.

        Args:
            job_identifier: The Amazon Resource Name (ARN) of the evaluation job you want to stop.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.stop_evaluation_job(job_identifier, request_options=request_options)
        )

    async def stop_flow_execution(
        self,
        flow_identifier: str,
        flow_alias_identifier: str,
        execution_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StopFlowExecutionResponse:
        """Stops an Amazon Bedrock flow's execution. This operation prevents further processing of the flow and changes
        the execution status to Aborted.

        Args:
            flow_identifier: The unique identifier of the flow.
            flow_alias_identifier: The unique identifier of the flow alias used for the execution.
            execution_identifier: The unique identifier of the flow execution to stop.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadGatewayException ConflictException DependencyFailedException
                InternalServerException ResourceNotFoundException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                DependencyFailedException | ThrottlingException | BedrockAgentRuntimeInternalServerException |
                BadGatewayException | RawError``."""
        return unwrap(
            await self._with_raw_response.stop_flow_execution(
                flow_identifier, flow_alias_identifier, execution_identifier, request_options=request_options
            ),
        )

    async def stop_ingestion_job(
        self,
        knowledge_base_id: str,
        data_source_id: str,
        ingestion_job_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StopIngestionJobResponse:
        """Stops a currently running data ingestion job. You can send a StartIngestionJob request again to ingest the
        rest of your data when you are ready.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base for the data ingestion job you want to stop.
            data_source_id: The unique identifier of the data source for the data ingestion job you want to stop.
            ingestion_job_id: The unique identifier of the data ingestion job you want to stop.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``BedrockAgentValidationException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.stop_ingestion_job(
                knowledge_base_id, data_source_id, ingestion_job_id, request_options=request_options
            ),
        )

    async def stop_model_customization_job(
        self, job_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Stops an active model customization job. For more information, see Custom models in the Amazon Bedrock User
        Guide.

        Args:
            job_identifier: Job identifier of the job to stop.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.stop_model_customization_job(job_identifier, request_options=request_options)
        )

    async def stop_model_invocation_job(
        self, job_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Stops a batch inference job. You're only charged for tokens that were already processed. For more
        information, see Stop a batch inference job.

        Args:
            job_identifier: The Amazon Resource Name (ARN) of the batch inference job to stop.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.stop_model_invocation_job(job_identifier, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncStopWithRawResponse:
        return self._with_raw_response


class StopWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def stop_advanced_prompt_optimization_job(
        self, job_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], StopAdvancedPromptOptimizationJobErrorBody]:
        """Stops an advanced prompt optimization job that is in progress.

        Args:
            job_identifier: The ARN or ID of the advanced prompt optimization job to stop.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/advanced-prompt-optimization-jobs/{jobIdentifier}/stop"
            ),
            path_params=[param[str]("jobIdentifier", job_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=stop_advanced_prompt_optimization_job_error_mapper,
            request_options=request_options,
        )

    def stop_batch_evaluation(
        self, batch_evaluation_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[StopBatchEvaluationResponse, StopBatchEvaluationErrorBody]:
        """Stops a running batch evaluation. Sessions that have already been evaluated retain their results.

        Args:
            batch_evaluation_id: The unique identifier of the batch evaluation to stop.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/evaluations/batch-evaluate/{batchEvaluationId}/stop"),
            path_params=[param[str]("batchEvaluationId", batch_evaluation_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StopBatchEvaluationResponse],
            error_mapper=stop_batch_evaluation_error_mapper,
            request_options=request_options,
        )

    def stop_evaluation_job(
        self, job_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], StopEvaluationJobErrorBody]:
        """Stops an evaluation job that is current being created or running.

        Args:
            job_identifier: The Amazon Resource Name (ARN) of the evaluation job you want to stop.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/evaluation-job/{jobIdentifier}/stop"
            ),
            path_params=[param[str]("jobIdentifier", job_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=stop_evaluation_job_error_mapper,
            request_options=request_options,
        )

    def stop_flow_execution(
        self,
        flow_identifier: str,
        flow_alias_identifier: str,
        execution_identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StopFlowExecutionResponse, StopFlowExecutionErrorBody]:
        """Stops an Amazon Bedrock flow's execution. This operation prevents further processing of the flow and changes
        the execution status to Aborted.

        Args:
            flow_identifier: The unique identifier of the flow.
            flow_alias_identifier: The unique identifier of the flow alias used for the execution.
            execution_identifier: The unique identifier of the flow execution to stop.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary(
                "/flows/{flowIdentifier}/aliases/{flowAliasIdentifier}/executions/{executionIdentifier}/stop"
            ),
            path_params=[
                param[str]("flowIdentifier", flow_identifier),
                param[str]("flowAliasIdentifier", flow_alias_identifier),
                param[str]("executionIdentifier", execution_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StopFlowExecutionResponse],
            error_mapper=stop_flow_execution_error_mapper,
            request_options=request_options,
        )

    def stop_ingestion_job(
        self,
        knowledge_base_id: str,
        data_source_id: str,
        ingestion_job_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StopIngestionJobResponse, StopIngestionJobErrorBody]:
        """Stops a currently running data ingestion job. You can send a StartIngestionJob request again to ingest the
        rest of your data when you are ready.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base for the data ingestion job you want to stop.
            data_source_id: The unique identifier of the data source for the data ingestion job you want to stop.
            ingestion_job_id: The unique identifier of the data ingestion job you want to stop.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/knowledgebases/{knowledgeBaseId}/datasources/{dataSourceId}/ingestionjobs/{ingestionJobId}/stop"
            ),
            path_params=[
                param[str]("knowledgeBaseId", knowledge_base_id),
                param[str]("dataSourceId", data_source_id),
                param[str]("ingestionJobId", ingestion_job_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StopIngestionJobResponse],
            error_mapper=stop_ingestion_job_error_mapper,
            request_options=request_options,
        )

    def stop_model_customization_job(
        self, job_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], StopModelCustomizationJobErrorBody]:
        """Stops an active model customization job. For more information, see Custom models in the Amazon Bedrock User
        Guide.

        Args:
            job_identifier: Job identifier of the job to stop.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/model-customization-jobs/{jobIdentifier}/stop"
            ),
            path_params=[param[str]("jobIdentifier", job_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=stop_model_customization_job_error_mapper,
            request_options=request_options,
        )

    def stop_model_invocation_job(
        self, job_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], StopModelInvocationJobErrorBody]:
        """Stops a batch inference job. You're only charged for tokens that were already processed. For more
        information, see Stop a batch inference job.

        Args:
            job_identifier: The Amazon Resource Name (ARN) of the batch inference job to stop.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/model-invocation-job/{jobIdentifier}/stop"
            ),
            path_params=[param[str]("jobIdentifier", job_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=stop_model_invocation_job_error_mapper,
            request_options=request_options,
        )


class AsyncStopWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def stop_advanced_prompt_optimization_job(
        self, job_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], StopAdvancedPromptOptimizationJobErrorBody]:
        """Stops an advanced prompt optimization job that is in progress.

        Args:
            job_identifier: The ARN or ID of the advanced prompt optimization job to stop.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/advanced-prompt-optimization-jobs/{jobIdentifier}/stop"
            ),
            path_params=[param[str]("jobIdentifier", job_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=stop_advanced_prompt_optimization_job_error_mapper,
            request_options=request_options,
        )

    async def stop_batch_evaluation(
        self, batch_evaluation_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[StopBatchEvaluationResponse, StopBatchEvaluationErrorBody]:
        """Stops a running batch evaluation. Sessions that have already been evaluated retain their results.

        Args:
            batch_evaluation_id: The unique identifier of the batch evaluation to stop.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/evaluations/batch-evaluate/{batchEvaluationId}/stop"),
            path_params=[param[str]("batchEvaluationId", batch_evaluation_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StopBatchEvaluationResponse],
            error_mapper=stop_batch_evaluation_error_mapper,
            request_options=request_options,
        )

    async def stop_evaluation_job(
        self, job_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], StopEvaluationJobErrorBody]:
        """Stops an evaluation job that is current being created or running.

        Args:
            job_identifier: The Amazon Resource Name (ARN) of the evaluation job you want to stop.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/evaluation-job/{jobIdentifier}/stop"
            ),
            path_params=[param[str]("jobIdentifier", job_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=stop_evaluation_job_error_mapper,
            request_options=request_options,
        )

    async def stop_flow_execution(
        self,
        flow_identifier: str,
        flow_alias_identifier: str,
        execution_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StopFlowExecutionResponse, StopFlowExecutionErrorBody]:
        """Stops an Amazon Bedrock flow's execution. This operation prevents further processing of the flow and changes
        the execution status to Aborted.

        Args:
            flow_identifier: The unique identifier of the flow.
            flow_alias_identifier: The unique identifier of the flow alias used for the execution.
            execution_identifier: The unique identifier of the flow execution to stop.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary(
                "/flows/{flowIdentifier}/aliases/{flowAliasIdentifier}/executions/{executionIdentifier}/stop"
            ),
            path_params=[
                param[str]("flowIdentifier", flow_identifier),
                param[str]("flowAliasIdentifier", flow_alias_identifier),
                param[str]("executionIdentifier", execution_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StopFlowExecutionResponse],
            error_mapper=stop_flow_execution_error_mapper,
            request_options=request_options,
        )

    async def stop_ingestion_job(
        self,
        knowledge_base_id: str,
        data_source_id: str,
        ingestion_job_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StopIngestionJobResponse, StopIngestionJobErrorBody]:
        """Stops a currently running data ingestion job. You can send a StartIngestionJob request again to ingest the
        rest of your data when you are ready.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base for the data ingestion job you want to stop.
            data_source_id: The unique identifier of the data source for the data ingestion job you want to stop.
            ingestion_job_id: The unique identifier of the data ingestion job you want to stop.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/knowledgebases/{knowledgeBaseId}/datasources/{dataSourceId}/ingestionjobs/{ingestionJobId}/stop"
            ),
            path_params=[
                param[str]("knowledgeBaseId", knowledge_base_id),
                param[str]("dataSourceId", data_source_id),
                param[str]("ingestionJobId", ingestion_job_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StopIngestionJobResponse],
            error_mapper=stop_ingestion_job_error_mapper,
            request_options=request_options,
        )

    async def stop_model_customization_job(
        self, job_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], StopModelCustomizationJobErrorBody]:
        """Stops an active model customization job. For more information, see Custom models in the Amazon Bedrock User
        Guide.

        Args:
            job_identifier: Job identifier of the job to stop.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/model-customization-jobs/{jobIdentifier}/stop"
            ),
            path_params=[param[str]("jobIdentifier", job_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=stop_model_customization_job_error_mapper,
            request_options=request_options,
        )

    async def stop_model_invocation_job(
        self, job_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], StopModelInvocationJobErrorBody]:
        """Stops a batch inference job. You're only charged for tokens that were already processed. For more
        information, see Stop a batch inference job.

        Args:
            job_identifier: The Amazon Resource Name (ARN) of the batch inference job to stop.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/model-invocation-job/{jobIdentifier}/stop"
            ),
            path_params=[param[str]("jobIdentifier", job_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=stop_model_invocation_job_error_mapper,
            request_options=request_options,
        )
