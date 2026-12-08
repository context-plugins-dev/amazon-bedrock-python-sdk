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
from ..errors.batch_delete_advanced_prompt_optimization_job_error import (
    BatchDeleteAdvancedPromptOptimizationJobErrorBody,
    batch_delete_advanced_prompt_optimization_job_error_mapper,
)
from ..errors.create_advanced_prompt_optimization_job_error import (
    CreateAdvancedPromptOptimizationJobErrorBody,
    create_advanced_prompt_optimization_job_error_mapper,
)
from ..errors.get_advanced_prompt_optimization_job_error import (
    GetAdvancedPromptOptimizationJobErrorBody,
    get_advanced_prompt_optimization_job_error_mapper,
)
from ..errors.list_advanced_prompt_optimization_jobs_error import (
    ListAdvancedPromptOptimizationJobsErrorBody,
    list_advanced_prompt_optimization_jobs_error_mapper,
)
from ..models.advanced_prompt_optimization_job_batch_delete_request import (
    AdvancedPromptOptimizationJobBatchDeleteRequest,
    AdvancedPromptOptimizationJobBatchDeleteRequestDict,
)
from ..models.advanced_prompt_optimization_jobs_request import (
    AdvancedPromptOptimizationJobsRequest,
    AdvancedPromptOptimizationJobsRequestDict,
)
from ..models.batch_delete_advanced_prompt_optimization_job_response import (
    BatchDeleteAdvancedPromptOptimizationJobResponse,
)
from ..models.create_advanced_prompt_optimization_job_response import CreateAdvancedPromptOptimizationJobResponse
from ..models.enums.sort_by import SortByOrStr
from ..models.enums.sort_order import SortOrderOrStr
from ..models.get_advanced_prompt_optimization_job_response import GetAdvancedPromptOptimizationJobResponse
from ..models.list_advanced_prompt_optimization_jobs_response import ListAdvancedPromptOptimizationJobsResponse
from ..server.server import Server


class AdvancedPromptOptimizationJobs:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AdvancedPromptOptimizationJobsWithRawResponse(client, server, auth)

    def batch_delete_advanced_prompt_optimization_job(
        self,
        *,
        body: (
            AdvancedPromptOptimizationJobBatchDeleteRequest | AdvancedPromptOptimizationJobBatchDeleteRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchDeleteAdvancedPromptOptimizationJobResponse:
        """Deletes one or more advanced prompt optimization jobs.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.batch_delete_advanced_prompt_optimization_job(
                body=body, request_options=request_options
            ),
        )

    def create_advanced_prompt_optimization_job(
        self,
        *,
        body: AdvancedPromptOptimizationJobsRequest | AdvancedPromptOptimizationJobsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateAdvancedPromptOptimizationJobResponse:
        """Creates an advanced prompt optimization job. The job optimizes your prompt templates for specific models
        using your evaluation dataset and criteria.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ServiceQuotaExceededException; TooManyTagsException;
                ValidationException InternalServerException ResourceNotFoundException ThrottlingException ``error`` is
                ``ConflictException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.create_advanced_prompt_optimization_job(body=body, request_options=request_options)
        )

    def get_advanced_prompt_optimization_job(
        self, job_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetAdvancedPromptOptimizationJobResponse:
        """Gets information about an advanced prompt optimization job.

        Args:
            job_identifier: The ARN or ID of the advanced prompt optimization job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_advanced_prompt_optimization_job(
                job_identifier, request_options=request_options
            ),
        )

    def list_advanced_prompt_optimization_jobs(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        sort_by: SortByOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAdvancedPromptOptimizationJobsResponse:
        """Lists the advanced prompt optimization jobs in your account.

        Args:
            max_results: The maximum number of results to return in the response.
            next_token: If the total number of results is greater than the maxResults value provided in the request, use
                this token in a subsequent request to get the next set of results.
            sort_by: The field to sort the results by.
            sort_order: The sort order for the results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_advanced_prompt_optimization_jobs(
                max_results=max_results,
                next_token=next_token,
                sort_by=sort_by,
                sort_order=sort_order,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AdvancedPromptOptimizationJobsWithRawResponse:
        return self._with_raw_response


class AsyncAdvancedPromptOptimizationJobs:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAdvancedPromptOptimizationJobsWithRawResponse(client, server, auth)

    async def batch_delete_advanced_prompt_optimization_job(
        self,
        *,
        body: (
            AdvancedPromptOptimizationJobBatchDeleteRequest | AdvancedPromptOptimizationJobBatchDeleteRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchDeleteAdvancedPromptOptimizationJobResponse:
        """Deletes one or more advanced prompt optimization jobs.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.batch_delete_advanced_prompt_optimization_job(
                body=body, request_options=request_options
            ),
        )

    async def create_advanced_prompt_optimization_job(
        self,
        *,
        body: AdvancedPromptOptimizationJobsRequest | AdvancedPromptOptimizationJobsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateAdvancedPromptOptimizationJobResponse:
        """Creates an advanced prompt optimization job. The job optimizes your prompt templates for specific models
        using your evaluation dataset and criteria.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ServiceQuotaExceededException; TooManyTagsException;
                ValidationException InternalServerException ResourceNotFoundException ThrottlingException ``error`` is
                ``ConflictException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_advanced_prompt_optimization_job(
                body=body, request_options=request_options
            ),
        )

    async def get_advanced_prompt_optimization_job(
        self, job_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetAdvancedPromptOptimizationJobResponse:
        """Gets information about an advanced prompt optimization job.

        Args:
            job_identifier: The ARN or ID of the advanced prompt optimization job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_advanced_prompt_optimization_job(
                job_identifier, request_options=request_options
            ),
        )

    async def list_advanced_prompt_optimization_jobs(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        sort_by: SortByOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAdvancedPromptOptimizationJobsResponse:
        """Lists the advanced prompt optimization jobs in your account.

        Args:
            max_results: The maximum number of results to return in the response.
            next_token: If the total number of results is greater than the maxResults value provided in the request, use
                this token in a subsequent request to get the next set of results.
            sort_by: The field to sort the results by.
            sort_order: The sort order for the results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_advanced_prompt_optimization_jobs(
                max_results=max_results,
                next_token=next_token,
                sort_by=sort_by,
                sort_order=sort_order,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncAdvancedPromptOptimizationJobsWithRawResponse:
        return self._with_raw_response


class AdvancedPromptOptimizationJobsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def batch_delete_advanced_prompt_optimization_job(
        self,
        *,
        body: (
            AdvancedPromptOptimizationJobBatchDeleteRequest | AdvancedPromptOptimizationJobBatchDeleteRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchDeleteAdvancedPromptOptimizationJobResponse, BatchDeleteAdvancedPromptOptimizationJobErrorBody]:
        """Deletes one or more advanced prompt optimization jobs.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/advanced-prompt-optimization-job/batch-delete"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AdvancedPromptOptimizationJobBatchDeleteRequest
                    | AdvancedPromptOptimizationJobBatchDeleteRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchDeleteAdvancedPromptOptimizationJobResponse],
            error_mapper=batch_delete_advanced_prompt_optimization_job_error_mapper,
            request_options=request_options,
        )

    def create_advanced_prompt_optimization_job(
        self,
        *,
        body: AdvancedPromptOptimizationJobsRequest | AdvancedPromptOptimizationJobsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAdvancedPromptOptimizationJobResponse, CreateAdvancedPromptOptimizationJobErrorBody]:
        """Creates an advanced prompt optimization job. The job optimizes your prompt templates for specific models
        using your evaluation dataset and criteria.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/advanced-prompt-optimization-jobs"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AdvancedPromptOptimizationJobsRequest | AdvancedPromptOptimizationJobsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateAdvancedPromptOptimizationJobResponse],
            error_mapper=create_advanced_prompt_optimization_job_error_mapper,
            request_options=request_options,
        )

    def get_advanced_prompt_optimization_job(
        self, job_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetAdvancedPromptOptimizationJobResponse, GetAdvancedPromptOptimizationJobErrorBody]:
        """Gets information about an advanced prompt optimization job.

        Args:
            job_identifier: The ARN or ID of the advanced prompt optimization job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/advanced-prompt-optimization-jobs/{jobIdentifier}"
            ),
            path_params=[param[str]("jobIdentifier", job_identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetAdvancedPromptOptimizationJobResponse],
            error_mapper=get_advanced_prompt_optimization_job_error_mapper,
            request_options=request_options,
        )

    def list_advanced_prompt_optimization_jobs(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        sort_by: SortByOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAdvancedPromptOptimizationJobsResponse, ListAdvancedPromptOptimizationJobsErrorBody]:
        """Lists the advanced prompt optimization jobs in your account.

        Args:
            max_results: The maximum number of results to return in the response.
            next_token: If the total number of results is greater than the maxResults value provided in the request, use
                this token in a subsequent request to get the next set of results.
            sort_by: The field to sort the results by.
            sort_order: The sort order for the results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/advanced-prompt-optimization-jobs"
            ),
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[SortByOrStr | None]("sortBy", sort_by),
                param[SortOrderOrStr | None]("sortOrder", sort_order),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAdvancedPromptOptimizationJobsResponse],
            error_mapper=list_advanced_prompt_optimization_jobs_error_mapper,
            request_options=request_options,
        )


class AsyncAdvancedPromptOptimizationJobsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def batch_delete_advanced_prompt_optimization_job(
        self,
        *,
        body: (
            AdvancedPromptOptimizationJobBatchDeleteRequest | AdvancedPromptOptimizationJobBatchDeleteRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchDeleteAdvancedPromptOptimizationJobResponse, BatchDeleteAdvancedPromptOptimizationJobErrorBody]:
        """Deletes one or more advanced prompt optimization jobs.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/advanced-prompt-optimization-job/batch-delete"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AdvancedPromptOptimizationJobBatchDeleteRequest
                    | AdvancedPromptOptimizationJobBatchDeleteRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchDeleteAdvancedPromptOptimizationJobResponse],
            error_mapper=batch_delete_advanced_prompt_optimization_job_error_mapper,
            request_options=request_options,
        )

    async def create_advanced_prompt_optimization_job(
        self,
        *,
        body: AdvancedPromptOptimizationJobsRequest | AdvancedPromptOptimizationJobsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAdvancedPromptOptimizationJobResponse, CreateAdvancedPromptOptimizationJobErrorBody]:
        """Creates an advanced prompt optimization job. The job optimizes your prompt templates for specific models
        using your evaluation dataset and criteria.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/advanced-prompt-optimization-jobs"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AdvancedPromptOptimizationJobsRequest | AdvancedPromptOptimizationJobsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateAdvancedPromptOptimizationJobResponse],
            error_mapper=create_advanced_prompt_optimization_job_error_mapper,
            request_options=request_options,
        )

    async def get_advanced_prompt_optimization_job(
        self, job_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetAdvancedPromptOptimizationJobResponse, GetAdvancedPromptOptimizationJobErrorBody]:
        """Gets information about an advanced prompt optimization job.

        Args:
            job_identifier: The ARN or ID of the advanced prompt optimization job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/advanced-prompt-optimization-jobs/{jobIdentifier}"
            ),
            path_params=[param[str]("jobIdentifier", job_identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetAdvancedPromptOptimizationJobResponse],
            error_mapper=get_advanced_prompt_optimization_job_error_mapper,
            request_options=request_options,
        )

    async def list_advanced_prompt_optimization_jobs(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        sort_by: SortByOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAdvancedPromptOptimizationJobsResponse, ListAdvancedPromptOptimizationJobsErrorBody]:
        """Lists the advanced prompt optimization jobs in your account.

        Args:
            max_results: The maximum number of results to return in the response.
            next_token: If the total number of results is greater than the maxResults value provided in the request, use
                this token in a subsequent request to get the next set of results.
            sort_by: The field to sort the results by.
            sort_order: The sort order for the results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/advanced-prompt-optimization-jobs"
            ),
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[SortByOrStr | None]("sortBy", sort_by),
                param[SortOrderOrStr | None]("sortOrder", sort_order),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAdvancedPromptOptimizationJobsResponse],
            error_mapper=list_advanced_prompt_optimization_jobs_error_mapper,
            request_options=request_options,
        )
