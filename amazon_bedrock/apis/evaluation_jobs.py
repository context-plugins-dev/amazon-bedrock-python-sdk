from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    RFC3339DateTime,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.batch_delete_evaluation_job_error import (
    BatchDeleteEvaluationJobErrorBody,
    batch_delete_evaluation_job_error_mapper,
)
from ..errors.create_evaluation_job_error import CreateEvaluationJobErrorBody, create_evaluation_job_error_mapper
from ..errors.get_evaluation_job_error import GetEvaluationJobErrorBody, get_evaluation_job_error_mapper
from ..errors.list_evaluation_jobs_error import ListEvaluationJobsErrorBody, list_evaluation_jobs_error_mapper
from ..models.batch_delete_evaluation_job_response import BatchDeleteEvaluationJobResponse
from ..models.create_evaluation_job_response import CreateEvaluationJobResponse
from ..models.enums.application_type_equals import ApplicationTypeEqualsOrStr
from ..models.enums.sort_by import SortByOrStr
from ..models.enums.sort_order import SortOrderOrStr
from ..models.enums.status_equals_amazon_bedrock_evaluation_jobs_api import (
    StatusEqualsAmazonBedrockEvaluationJobsApiOrStr,
)
from ..models.evaluation_jobs_batch_delete_request import (
    EvaluationJobsBatchDeleteRequest,
    EvaluationJobsBatchDeleteRequestDict,
)
from ..models.evaluation_jobs_request import EvaluationJobsRequest, EvaluationJobsRequestDict
from ..models.get_evaluation_job_response import GetEvaluationJobResponse
from ..models.list_evaluation_jobs_response import ListEvaluationJobsResponse
from ..server.server import Server


class EvaluationJobs:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = EvaluationJobsWithRawResponse(client, server, auth)

    def batch_delete_evaluation_job(
        self,
        *,
        body: EvaluationJobsBatchDeleteRequest | EvaluationJobsBatchDeleteRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchDeleteEvaluationJobResponse:
        """Deletes a batch of evaluation jobs. An evaluation job can only be deleted if it has following status FAILED,
        COMPLETED, and STOPPED. You can request up to 25 model evaluation jobs be deleted in a single request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.batch_delete_evaluation_job(body=body, request_options=request_options))

    def create_evaluation_job(
        self,
        *,
        body: EvaluationJobsRequest | EvaluationJobsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateEvaluationJobResponse:
        """Creates an evaluation job.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ServiceQuotaExceededException; ValidationException
                InternalServerException ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.create_evaluation_job(body=body, request_options=request_options))

    def get_evaluation_job(
        self, job_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetEvaluationJobResponse:
        """Gets information about an evaluation job, such as the status of the job.

        Args:
            job_identifier: The Amazon Resource Name (ARN) of the evaluation job you want get information on.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_evaluation_job(job_identifier, request_options=request_options))

    def list_evaluation_jobs(
        self,
        *,
        creation_time_after: RFC3339DateTime | None = None,
        creation_time_before: RFC3339DateTime | None = None,
        status_equals: StatusEqualsAmazonBedrockEvaluationJobsApiOrStr | None = None,
        application_type_equals: ApplicationTypeEqualsOrStr | None = None,
        name_contains: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        sort_by: SortByOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListEvaluationJobsResponse:
        """Lists all existing evaluation jobs.

        Args:
            creation_time_after: A filter to only list evaluation jobs created after a specified time.
            creation_time_before: A filter to only list evaluation jobs created before a specified time.
            status_equals: A filter to only list evaluation jobs that are of a certain status.
            application_type_equals: A filter to only list evaluation jobs that are either model evaluations or
                knowledge base evaluations.
            name_contains: A filter to only list evaluation jobs that contain a specified string in the job name.
            max_results: The maximum number of results to return.
            next_token: Continuation token from the previous response, for Amazon Bedrock to list the next set of
                results.
            sort_by: Specifies a creation time to sort the list of evaluation jobs by when they were created.
            sort_order: Specifies whether to sort the list of evaluation jobs by either ascending or descending order.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_evaluation_jobs(
                creation_time_after=creation_time_after,
                creation_time_before=creation_time_before,
                status_equals=status_equals,
                application_type_equals=application_type_equals,
                name_contains=name_contains,
                max_results=max_results,
                next_token=next_token,
                sort_by=sort_by,
                sort_order=sort_order,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> EvaluationJobsWithRawResponse:
        return self._with_raw_response


class AsyncEvaluationJobs:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncEvaluationJobsWithRawResponse(client, server, auth)

    async def batch_delete_evaluation_job(
        self,
        *,
        body: EvaluationJobsBatchDeleteRequest | EvaluationJobsBatchDeleteRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchDeleteEvaluationJobResponse:
        """Deletes a batch of evaluation jobs. An evaluation job can only be deleted if it has following status FAILED,
        COMPLETED, and STOPPED. You can request up to 25 model evaluation jobs be deleted in a single request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.batch_delete_evaluation_job(body=body, request_options=request_options)
        )

    async def create_evaluation_job(
        self,
        *,
        body: EvaluationJobsRequest | EvaluationJobsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateEvaluationJobResponse:
        """Creates an evaluation job.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ServiceQuotaExceededException; ValidationException
                InternalServerException ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.create_evaluation_job(body=body, request_options=request_options))

    async def get_evaluation_job(
        self, job_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetEvaluationJobResponse:
        """Gets information about an evaluation job, such as the status of the job.

        Args:
            job_identifier: The Amazon Resource Name (ARN) of the evaluation job you want get information on.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_evaluation_job(job_identifier, request_options=request_options))

    async def list_evaluation_jobs(
        self,
        *,
        creation_time_after: RFC3339DateTime | None = None,
        creation_time_before: RFC3339DateTime | None = None,
        status_equals: StatusEqualsAmazonBedrockEvaluationJobsApiOrStr | None = None,
        application_type_equals: ApplicationTypeEqualsOrStr | None = None,
        name_contains: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        sort_by: SortByOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListEvaluationJobsResponse:
        """Lists all existing evaluation jobs.

        Args:
            creation_time_after: A filter to only list evaluation jobs created after a specified time.
            creation_time_before: A filter to only list evaluation jobs created before a specified time.
            status_equals: A filter to only list evaluation jobs that are of a certain status.
            application_type_equals: A filter to only list evaluation jobs that are either model evaluations or
                knowledge base evaluations.
            name_contains: A filter to only list evaluation jobs that contain a specified string in the job name.
            max_results: The maximum number of results to return.
            next_token: Continuation token from the previous response, for Amazon Bedrock to list the next set of
                results.
            sort_by: Specifies a creation time to sort the list of evaluation jobs by when they were created.
            sort_order: Specifies whether to sort the list of evaluation jobs by either ascending or descending order.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_evaluation_jobs(
                creation_time_after=creation_time_after,
                creation_time_before=creation_time_before,
                status_equals=status_equals,
                application_type_equals=application_type_equals,
                name_contains=name_contains,
                max_results=max_results,
                next_token=next_token,
                sort_by=sort_by,
                sort_order=sort_order,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncEvaluationJobsWithRawResponse:
        return self._with_raw_response


class EvaluationJobsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def batch_delete_evaluation_job(
        self,
        *,
        body: EvaluationJobsBatchDeleteRequest | EvaluationJobsBatchDeleteRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchDeleteEvaluationJobResponse, BatchDeleteEvaluationJobErrorBody]:
        """Deletes a batch of evaluation jobs. An evaluation job can only be deleted if it has following status FAILED,
        COMPLETED, and STOPPED. You can request up to 25 model evaluation jobs be deleted in a single request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/evaluation-jobs/batch-delete"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EvaluationJobsBatchDeleteRequest | EvaluationJobsBatchDeleteRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchDeleteEvaluationJobResponse],
            error_mapper=batch_delete_evaluation_job_error_mapper,
            request_options=request_options,
        )

    def create_evaluation_job(
        self,
        *,
        body: EvaluationJobsRequest | EvaluationJobsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateEvaluationJobResponse, CreateEvaluationJobErrorBody]:
        """Creates an evaluation job.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api("/evaluation-jobs"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EvaluationJobsRequest | EvaluationJobsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateEvaluationJobResponse],
            error_mapper=create_evaluation_job_error_mapper,
            request_options=request_options,
        )

    def get_evaluation_job(
        self, job_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetEvaluationJobResponse, GetEvaluationJobErrorBody]:
        """Gets information about an evaluation job, such as the status of the job.

        Args:
            job_identifier: The Amazon Resource Name (ARN) of the evaluation job you want get information on.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/evaluation-jobs/{jobIdentifier}"
            ),
            path_params=[param[str]("jobIdentifier", job_identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetEvaluationJobResponse],
            error_mapper=get_evaluation_job_error_mapper,
            request_options=request_options,
        )

    def list_evaluation_jobs(
        self,
        *,
        creation_time_after: RFC3339DateTime | None = None,
        creation_time_before: RFC3339DateTime | None = None,
        status_equals: StatusEqualsAmazonBedrockEvaluationJobsApiOrStr | None = None,
        application_type_equals: ApplicationTypeEqualsOrStr | None = None,
        name_contains: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        sort_by: SortByOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListEvaluationJobsResponse, ListEvaluationJobsErrorBody]:
        """Lists all existing evaluation jobs.

        Args:
            creation_time_after: A filter to only list evaluation jobs created after a specified time.
            creation_time_before: A filter to only list evaluation jobs created before a specified time.
            status_equals: A filter to only list evaluation jobs that are of a certain status.
            application_type_equals: A filter to only list evaluation jobs that are either model evaluations or
                knowledge base evaluations.
            name_contains: A filter to only list evaluation jobs that contain a specified string in the job name.
            max_results: The maximum number of results to return.
            next_token: Continuation token from the previous response, for Amazon Bedrock to list the next set of
                results.
            sort_by: Specifies a creation time to sort the list of evaluation jobs by when they were created.
            sort_order: Specifies whether to sort the list of evaluation jobs by either ascending or descending order.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api("/evaluation-jobs"),
            query_params=[
                param[RFC3339DateTime | None]("creationTimeAfter", creation_time_after),
                param[RFC3339DateTime | None]("creationTimeBefore", creation_time_before),
                param[StatusEqualsAmazonBedrockEvaluationJobsApiOrStr | None]("statusEquals", status_equals),
                param[ApplicationTypeEqualsOrStr | None]("applicationTypeEquals", application_type_equals),
                param[str | None]("nameContains", name_contains),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[SortByOrStr | None]("sortBy", sort_by),
                param[SortOrderOrStr | None]("sortOrder", sort_order),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListEvaluationJobsResponse],
            error_mapper=list_evaluation_jobs_error_mapper,
            request_options=request_options,
        )


class AsyncEvaluationJobsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def batch_delete_evaluation_job(
        self,
        *,
        body: EvaluationJobsBatchDeleteRequest | EvaluationJobsBatchDeleteRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchDeleteEvaluationJobResponse, BatchDeleteEvaluationJobErrorBody]:
        """Deletes a batch of evaluation jobs. An evaluation job can only be deleted if it has following status FAILED,
        COMPLETED, and STOPPED. You can request up to 25 model evaluation jobs be deleted in a single request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/evaluation-jobs/batch-delete"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EvaluationJobsBatchDeleteRequest | EvaluationJobsBatchDeleteRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchDeleteEvaluationJobResponse],
            error_mapper=batch_delete_evaluation_job_error_mapper,
            request_options=request_options,
        )

    async def create_evaluation_job(
        self,
        *,
        body: EvaluationJobsRequest | EvaluationJobsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateEvaluationJobResponse, CreateEvaluationJobErrorBody]:
        """Creates an evaluation job.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api("/evaluation-jobs"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EvaluationJobsRequest | EvaluationJobsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateEvaluationJobResponse],
            error_mapper=create_evaluation_job_error_mapper,
            request_options=request_options,
        )

    async def get_evaluation_job(
        self, job_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetEvaluationJobResponse, GetEvaluationJobErrorBody]:
        """Gets information about an evaluation job, such as the status of the job.

        Args:
            job_identifier: The Amazon Resource Name (ARN) of the evaluation job you want get information on.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/evaluation-jobs/{jobIdentifier}"
            ),
            path_params=[param[str]("jobIdentifier", job_identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetEvaluationJobResponse],
            error_mapper=get_evaluation_job_error_mapper,
            request_options=request_options,
        )

    async def list_evaluation_jobs(
        self,
        *,
        creation_time_after: RFC3339DateTime | None = None,
        creation_time_before: RFC3339DateTime | None = None,
        status_equals: StatusEqualsAmazonBedrockEvaluationJobsApiOrStr | None = None,
        application_type_equals: ApplicationTypeEqualsOrStr | None = None,
        name_contains: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        sort_by: SortByOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListEvaluationJobsResponse, ListEvaluationJobsErrorBody]:
        """Lists all existing evaluation jobs.

        Args:
            creation_time_after: A filter to only list evaluation jobs created after a specified time.
            creation_time_before: A filter to only list evaluation jobs created before a specified time.
            status_equals: A filter to only list evaluation jobs that are of a certain status.
            application_type_equals: A filter to only list evaluation jobs that are either model evaluations or
                knowledge base evaluations.
            name_contains: A filter to only list evaluation jobs that contain a specified string in the job name.
            max_results: The maximum number of results to return.
            next_token: Continuation token from the previous response, for Amazon Bedrock to list the next set of
                results.
            sort_by: Specifies a creation time to sort the list of evaluation jobs by when they were created.
            sort_order: Specifies whether to sort the list of evaluation jobs by either ascending or descending order.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api("/evaluation-jobs"),
            query_params=[
                param[RFC3339DateTime | None]("creationTimeAfter", creation_time_after),
                param[RFC3339DateTime | None]("creationTimeBefore", creation_time_before),
                param[StatusEqualsAmazonBedrockEvaluationJobsApiOrStr | None]("statusEquals", status_equals),
                param[ApplicationTypeEqualsOrStr | None]("applicationTypeEquals", application_type_equals),
                param[str | None]("nameContains", name_contains),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[SortByOrStr | None]("sortBy", sort_by),
                param[SortOrderOrStr | None]("sortOrder", sort_order),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListEvaluationJobsResponse],
            error_mapper=list_evaluation_jobs_error_mapper,
            request_options=request_options,
        )
