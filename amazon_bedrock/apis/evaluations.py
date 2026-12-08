from __future__ import annotations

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
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.delete_batch_evaluation_error import DeleteBatchEvaluationErrorBody, delete_batch_evaluation_error_mapper
from ..errors.evaluate_error import EvaluateErrorBody, evaluate_error_mapper
from ..errors.get_batch_evaluation_error import GetBatchEvaluationErrorBody, get_batch_evaluation_error_mapper
from ..errors.list_batch_evaluations_error import ListBatchEvaluationsErrorBody, list_batch_evaluations_error_mapper
from ..errors.start_batch_evaluation_error import StartBatchEvaluationErrorBody, start_batch_evaluation_error_mapper
from ..models.delete_batch_evaluation_response import DeleteBatchEvaluationResponse
from ..models.evaluate_response import EvaluateResponse
from ..models.evaluations_batch_evaluate_request import (
    EvaluationsBatchEvaluateRequest,
    EvaluationsBatchEvaluateRequestDict,
)
from ..models.evaluations_evaluate_request import EvaluationsEvaluateRequest, EvaluationsEvaluateRequestDict
from ..models.get_batch_evaluation_response import GetBatchEvaluationResponse
from ..models.list_batch_evaluations_response import ListBatchEvaluationsResponse
from ..models.start_batch_evaluation_response import StartBatchEvaluationResponse
from ..server.server import Server


class Evaluations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = EvaluationsWithRawResponse(client, server, auth)

    def delete_batch_evaluation(
        self, batch_evaluation_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteBatchEvaluationResponse:
        """Deletes a batch evaluation and its associated results.

        Args:
            batch_evaluation_id: The unique identifier of the batch evaluation to delete.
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
            self._with_raw_response.delete_batch_evaluation(batch_evaluation_id, request_options=request_options)
        )

    def evaluate(
        self,
        evaluator_id: str,
        *,
        body: EvaluationsEvaluateRequest | EvaluationsEvaluateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> EvaluateResponse:
        """Performs on-demand evaluation of agent traces using a specified evaluator. This synchronous API accepts
        traces in OpenTelemetry format and returns immediate scoring results with detailed explanations.

        Args:
            evaluator_id: The unique identifier of the evaluator to use for scoring. Can be a built-in evaluator (e.g.,
                Builtin.Helpfulness, Builtin.Correctness) or a custom evaluator Id created through the control plane
                API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; DuplicateIdException InternalServerException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException UnauthorizedException
                ValidationException ``error`` is ``BedrockAgentcoreValidationException | UnauthorizedException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.evaluate(evaluator_id, body=body, request_options=request_options))

    def get_batch_evaluation(
        self, batch_evaluation_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetBatchEvaluationResponse:
        """Retrieves detailed information about a batch evaluation, including its status, configuration, results, and
        any error details.

        Args:
            batch_evaluation_id: The unique identifier of the batch evaluation to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                UnauthorizedException ValidationException ``error`` is ``BedrockAgentcoreValidationException |
                UnauthorizedException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_batch_evaluation(batch_evaluation_id, request_options=request_options)
        )

    def list_batch_evaluations(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListBatchEvaluationsResponse:
        """Lists all batch evaluations in the account, providing summary information about each evaluation's status and
        configuration.

        Args:
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException UnauthorizedException
                ValidationException ``error`` is ``BedrockAgentcoreValidationException | UnauthorizedException |
                AccessDeniedException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_batch_evaluations(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def start_batch_evaluation(
        self,
        *,
        body: EvaluationsBatchEvaluateRequest | EvaluationsBatchEvaluateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartBatchEvaluationResponse:
        """Starts a batch evaluation job that evaluates agent performance across multiple sessions. Batch evaluations
        pull agent traces from CloudWatch Logs or an existing online evaluation configuration and run specified
        evaluators and insights against them.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException UnauthorizedException ValidationException ``error`` is
                ``BedrockAgentcoreValidationException | UnauthorizedException | ServiceQuotaExceededException |
                AccessDeniedException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.start_batch_evaluation(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> EvaluationsWithRawResponse:
        return self._with_raw_response


class AsyncEvaluations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncEvaluationsWithRawResponse(client, server, auth)

    async def delete_batch_evaluation(
        self, batch_evaluation_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteBatchEvaluationResponse:
        """Deletes a batch evaluation and its associated results.

        Args:
            batch_evaluation_id: The unique identifier of the batch evaluation to delete.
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
            await self._with_raw_response.delete_batch_evaluation(batch_evaluation_id, request_options=request_options)
        )

    async def evaluate(
        self,
        evaluator_id: str,
        *,
        body: EvaluationsEvaluateRequest | EvaluationsEvaluateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> EvaluateResponse:
        """Performs on-demand evaluation of agent traces using a specified evaluator. This synchronous API accepts
        traces in OpenTelemetry format and returns immediate scoring results with detailed explanations.

        Args:
            evaluator_id: The unique identifier of the evaluator to use for scoring. Can be a built-in evaluator (e.g.,
                Builtin.Helpfulness, Builtin.Correctness) or a custom evaluator Id created through the control plane
                API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; DuplicateIdException InternalServerException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException UnauthorizedException
                ValidationException ``error`` is ``BedrockAgentcoreValidationException | UnauthorizedException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.evaluate(evaluator_id, body=body, request_options=request_options))

    async def get_batch_evaluation(
        self, batch_evaluation_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetBatchEvaluationResponse:
        """Retrieves detailed information about a batch evaluation, including its status, configuration, results, and
        any error details.

        Args:
            batch_evaluation_id: The unique identifier of the batch evaluation to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                UnauthorizedException ValidationException ``error`` is ``BedrockAgentcoreValidationException |
                UnauthorizedException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_batch_evaluation(batch_evaluation_id, request_options=request_options)
        )

    async def list_batch_evaluations(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListBatchEvaluationsResponse:
        """Lists all batch evaluations in the account, providing summary information about each evaluation's status and
        configuration.

        Args:
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException UnauthorizedException
                ValidationException ``error`` is ``BedrockAgentcoreValidationException | UnauthorizedException |
                AccessDeniedException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_batch_evaluations(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def start_batch_evaluation(
        self,
        *,
        body: EvaluationsBatchEvaluateRequest | EvaluationsBatchEvaluateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartBatchEvaluationResponse:
        """Starts a batch evaluation job that evaluates agent performance across multiple sessions. Batch evaluations
        pull agent traces from CloudWatch Logs or an existing online evaluation configuration and run specified
        evaluators and insights against them.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException UnauthorizedException ValidationException ``error`` is
                ``BedrockAgentcoreValidationException | UnauthorizedException | ServiceQuotaExceededException |
                AccessDeniedException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.start_batch_evaluation(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncEvaluationsWithRawResponse:
        return self._with_raw_response


class EvaluationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_batch_evaluation(
        self, batch_evaluation_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteBatchEvaluationResponse, DeleteBatchEvaluationErrorBody]:
        """Deletes a batch evaluation and its associated results.

        Args:
            batch_evaluation_id: The unique identifier of the batch evaluation to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/evaluations/batch-evaluate/{batchEvaluationId}"),
            path_params=[param[str]("batchEvaluationId", batch_evaluation_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteBatchEvaluationResponse],
            error_mapper=delete_batch_evaluation_error_mapper,
            request_options=request_options,
        )

    def evaluate(
        self,
        evaluator_id: str,
        *,
        body: EvaluationsEvaluateRequest | EvaluationsEvaluateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[EvaluateResponse, EvaluateErrorBody]:
        """Performs on-demand evaluation of agent traces using a specified evaluator. This synchronous API accepts
        traces in OpenTelemetry format and returns immediate scoring results with detailed explanations.

        Args:
            evaluator_id: The unique identifier of the evaluator to use for scoring. Can be a built-in evaluator (e.g.,
                Builtin.Helpfulness, Builtin.Correctness) or a custom evaluator Id created through the control plane
                API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/evaluations/evaluate/{evaluatorId}"),
            path_params=[param[str]("evaluatorId", evaluator_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EvaluationsEvaluateRequest | EvaluationsEvaluateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[EvaluateResponse],
            error_mapper=evaluate_error_mapper,
            request_options=request_options,
        )

    def get_batch_evaluation(
        self, batch_evaluation_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetBatchEvaluationResponse, GetBatchEvaluationErrorBody]:
        """Retrieves detailed information about a batch evaluation, including its status, configuration, results, and
        any error details.

        Args:
            batch_evaluation_id: The unique identifier of the batch evaluation to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/evaluations/batch-evaluate/{batchEvaluationId}"),
            path_params=[param[str]("batchEvaluationId", batch_evaluation_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetBatchEvaluationResponse],
            error_mapper=get_batch_evaluation_error_mapper,
            request_options=request_options,
        )

    def list_batch_evaluations(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListBatchEvaluationsResponse, ListBatchEvaluationsErrorBody]:
        """Lists all batch evaluations in the account, providing summary information about each evaluation's status and
        configuration.

        Args:
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/evaluations/batch-evaluate"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListBatchEvaluationsResponse],
            error_mapper=list_batch_evaluations_error_mapper,
            request_options=request_options,
        )

    def start_batch_evaluation(
        self,
        *,
        body: EvaluationsBatchEvaluateRequest | EvaluationsBatchEvaluateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartBatchEvaluationResponse, StartBatchEvaluationErrorBody]:
        """Starts a batch evaluation job that evaluates agent performance across multiple sessions. Batch evaluations
        pull agent traces from CloudWatch Logs or an existing online evaluation configuration and run specified
        evaluators and insights against them.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/evaluations/batch-evaluate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EvaluationsBatchEvaluateRequest | EvaluationsBatchEvaluateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartBatchEvaluationResponse],
            error_mapper=start_batch_evaluation_error_mapper,
            request_options=request_options,
        )


class AsyncEvaluationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_batch_evaluation(
        self, batch_evaluation_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteBatchEvaluationResponse, DeleteBatchEvaluationErrorBody]:
        """Deletes a batch evaluation and its associated results.

        Args:
            batch_evaluation_id: The unique identifier of the batch evaluation to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/evaluations/batch-evaluate/{batchEvaluationId}"),
            path_params=[param[str]("batchEvaluationId", batch_evaluation_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteBatchEvaluationResponse],
            error_mapper=delete_batch_evaluation_error_mapper,
            request_options=request_options,
        )

    async def evaluate(
        self,
        evaluator_id: str,
        *,
        body: EvaluationsEvaluateRequest | EvaluationsEvaluateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[EvaluateResponse, EvaluateErrorBody]:
        """Performs on-demand evaluation of agent traces using a specified evaluator. This synchronous API accepts
        traces in OpenTelemetry format and returns immediate scoring results with detailed explanations.

        Args:
            evaluator_id: The unique identifier of the evaluator to use for scoring. Can be a built-in evaluator (e.g.,
                Builtin.Helpfulness, Builtin.Correctness) or a custom evaluator Id created through the control plane
                API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/evaluations/evaluate/{evaluatorId}"),
            path_params=[param[str]("evaluatorId", evaluator_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EvaluationsEvaluateRequest | EvaluationsEvaluateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[EvaluateResponse],
            error_mapper=evaluate_error_mapper,
            request_options=request_options,
        )

    async def get_batch_evaluation(
        self, batch_evaluation_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetBatchEvaluationResponse, GetBatchEvaluationErrorBody]:
        """Retrieves detailed information about a batch evaluation, including its status, configuration, results, and
        any error details.

        Args:
            batch_evaluation_id: The unique identifier of the batch evaluation to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/evaluations/batch-evaluate/{batchEvaluationId}"),
            path_params=[param[str]("batchEvaluationId", batch_evaluation_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetBatchEvaluationResponse],
            error_mapper=get_batch_evaluation_error_mapper,
            request_options=request_options,
        )

    async def list_batch_evaluations(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListBatchEvaluationsResponse, ListBatchEvaluationsErrorBody]:
        """Lists all batch evaluations in the account, providing summary information about each evaluation's status and
        configuration.

        Args:
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/evaluations/batch-evaluate"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListBatchEvaluationsResponse],
            error_mapper=list_batch_evaluations_error_mapper,
            request_options=request_options,
        )

    async def start_batch_evaluation(
        self,
        *,
        body: EvaluationsBatchEvaluateRequest | EvaluationsBatchEvaluateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartBatchEvaluationResponse, StartBatchEvaluationErrorBody]:
        """Starts a batch evaluation job that evaluates agent performance across multiple sessions. Batch evaluations
        pull agent traces from CloudWatch Logs or an existing online evaluation configuration and run specified
        evaluators and insights against them.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/evaluations/batch-evaluate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EvaluationsBatchEvaluateRequest | EvaluationsBatchEvaluateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartBatchEvaluationResponse],
            error_mapper=start_batch_evaluation_error_mapper,
            request_options=request_options,
        )
