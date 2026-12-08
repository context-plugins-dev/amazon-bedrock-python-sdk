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
from ..errors.create_model_import_job_error import CreateModelImportJobErrorBody, create_model_import_job_error_mapper
from ..errors.get_model_import_job_error import GetModelImportJobErrorBody, get_model_import_job_error_mapper
from ..errors.list_model_import_jobs_error import ListModelImportJobsErrorBody, list_model_import_jobs_error_mapper
from ..models.create_model_import_job_response import CreateModelImportJobResponse
from ..models.enums.sort_by import SortByOrStr
from ..models.enums.sort_order import SortOrderOrStr
from ..models.enums.status_equals import StatusEqualsOrStr
from ..models.get_model_import_job_response import GetModelImportJobResponse
from ..models.list_model_import_jobs_response import ListModelImportJobsResponse
from ..models.model_import_jobs_request import ModelImportJobsRequest, ModelImportJobsRequestDict
from ..server.server import Server


class ModelImportJobs:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ModelImportJobsWithRawResponse(client, server, auth)

    def create_model_import_job(
        self,
        *,
        body: ModelImportJobsRequest | ModelImportJobsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateModelImportJobResponse:
        """Creates a model import job to import model that you have customized in other environments, such as Amazon
        SageMaker. For more information, see Import a customized model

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
        return unwrap(self._with_raw_response.create_model_import_job(body=body, request_options=request_options))

    def get_model_import_job(
        self, job_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetModelImportJobResponse:
        """Retrieves the properties associated with import model job, including the status of the job. For more
        information, see Import a customized model in the Amazon Bedrock User Guide.

        Args:
            job_identifier: The identifier of the import job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_model_import_job(job_identifier, request_options=request_options))

    def list_model_import_jobs(
        self,
        *,
        creation_time_after: RFC3339DateTime | None = None,
        creation_time_before: RFC3339DateTime | None = None,
        status_equals: StatusEqualsOrStr | None = None,
        name_contains: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        sort_by: SortByOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListModelImportJobsResponse:
        """Returns a list of import jobs you've submitted. You can filter the results to return based on one or more
        criteria. For more information, see Import a customized model in the Amazon Bedrock User Guide.

        Args:
            creation_time_after: Return import jobs that were created after the specified time.
            creation_time_before: Return import jobs that were created before the specified time.
            status_equals: Return imported jobs with the specified status.
            name_contains: Return imported jobs only if the job name contains these characters.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            sort_by: The field to sort by in the returned list of imported jobs.
            sort_order: Specifies whether to sort the results in ascending or descending order.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_model_import_jobs(
                creation_time_after=creation_time_after,
                creation_time_before=creation_time_before,
                status_equals=status_equals,
                name_contains=name_contains,
                max_results=max_results,
                next_token=next_token,
                sort_by=sort_by,
                sort_order=sort_order,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> ModelImportJobsWithRawResponse:
        return self._with_raw_response


class AsyncModelImportJobs:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncModelImportJobsWithRawResponse(client, server, auth)

    async def create_model_import_job(
        self,
        *,
        body: ModelImportJobsRequest | ModelImportJobsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateModelImportJobResponse:
        """Creates a model import job to import model that you have customized in other environments, such as Amazon
        SageMaker. For more information, see Import a customized model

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
        return unwrap(await self._with_raw_response.create_model_import_job(body=body, request_options=request_options))

    async def get_model_import_job(
        self, job_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetModelImportJobResponse:
        """Retrieves the properties associated with import model job, including the status of the job. For more
        information, see Import a customized model in the Amazon Bedrock User Guide.

        Args:
            job_identifier: The identifier of the import job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_model_import_job(job_identifier, request_options=request_options)
        )

    async def list_model_import_jobs(
        self,
        *,
        creation_time_after: RFC3339DateTime | None = None,
        creation_time_before: RFC3339DateTime | None = None,
        status_equals: StatusEqualsOrStr | None = None,
        name_contains: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        sort_by: SortByOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListModelImportJobsResponse:
        """Returns a list of import jobs you've submitted. You can filter the results to return based on one or more
        criteria. For more information, see Import a customized model in the Amazon Bedrock User Guide.

        Args:
            creation_time_after: Return import jobs that were created after the specified time.
            creation_time_before: Return import jobs that were created before the specified time.
            status_equals: Return imported jobs with the specified status.
            name_contains: Return imported jobs only if the job name contains these characters.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            sort_by: The field to sort by in the returned list of imported jobs.
            sort_order: Specifies whether to sort the results in ascending or descending order.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_model_import_jobs(
                creation_time_after=creation_time_after,
                creation_time_before=creation_time_before,
                status_equals=status_equals,
                name_contains=name_contains,
                max_results=max_results,
                next_token=next_token,
                sort_by=sort_by,
                sort_order=sort_order,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncModelImportJobsWithRawResponse:
        return self._with_raw_response


class ModelImportJobsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_model_import_job(
        self,
        *,
        body: ModelImportJobsRequest | ModelImportJobsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateModelImportJobResponse, CreateModelImportJobErrorBody]:
        """Creates a model import job to import model that you have customized in other environments, such as Amazon
        SageMaker. For more information, see Import a customized model

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/model-import-jobs"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ModelImportJobsRequest | ModelImportJobsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateModelImportJobResponse],
            error_mapper=create_model_import_job_error_mapper,
            request_options=request_options,
        )

    def get_model_import_job(
        self, job_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetModelImportJobResponse, GetModelImportJobErrorBody]:
        """Retrieves the properties associated with import model job, including the status of the job. For more
        information, see Import a customized model in the Amazon Bedrock User Guide.

        Args:
            job_identifier: The identifier of the import job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/model-import-jobs/{jobIdentifier}"
            ),
            path_params=[param[str]("jobIdentifier", job_identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetModelImportJobResponse],
            error_mapper=get_model_import_job_error_mapper,
            request_options=request_options,
        )

    def list_model_import_jobs(
        self,
        *,
        creation_time_after: RFC3339DateTime | None = None,
        creation_time_before: RFC3339DateTime | None = None,
        status_equals: StatusEqualsOrStr | None = None,
        name_contains: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        sort_by: SortByOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListModelImportJobsResponse, ListModelImportJobsErrorBody]:
        """Returns a list of import jobs you've submitted. You can filter the results to return based on one or more
        criteria. For more information, see Import a customized model in the Amazon Bedrock User Guide.

        Args:
            creation_time_after: Return import jobs that were created after the specified time.
            creation_time_before: Return import jobs that were created before the specified time.
            status_equals: Return imported jobs with the specified status.
            name_contains: Return imported jobs only if the job name contains these characters.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            sort_by: The field to sort by in the returned list of imported jobs.
            sort_order: Specifies whether to sort the results in ascending or descending order.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/model-import-jobs"
            ),
            query_params=[
                param[RFC3339DateTime | None]("creationTimeAfter", creation_time_after),
                param[RFC3339DateTime | None]("creationTimeBefore", creation_time_before),
                param[StatusEqualsOrStr | None]("statusEquals", status_equals),
                param[str | None]("nameContains", name_contains),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[SortByOrStr | None]("sortBy", sort_by),
                param[SortOrderOrStr | None]("sortOrder", sort_order),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListModelImportJobsResponse],
            error_mapper=list_model_import_jobs_error_mapper,
            request_options=request_options,
        )


class AsyncModelImportJobsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_model_import_job(
        self,
        *,
        body: ModelImportJobsRequest | ModelImportJobsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateModelImportJobResponse, CreateModelImportJobErrorBody]:
        """Creates a model import job to import model that you have customized in other environments, such as Amazon
        SageMaker. For more information, see Import a customized model

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/model-import-jobs"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ModelImportJobsRequest | ModelImportJobsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateModelImportJobResponse],
            error_mapper=create_model_import_job_error_mapper,
            request_options=request_options,
        )

    async def get_model_import_job(
        self, job_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetModelImportJobResponse, GetModelImportJobErrorBody]:
        """Retrieves the properties associated with import model job, including the status of the job. For more
        information, see Import a customized model in the Amazon Bedrock User Guide.

        Args:
            job_identifier: The identifier of the import job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/model-import-jobs/{jobIdentifier}"
            ),
            path_params=[param[str]("jobIdentifier", job_identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetModelImportJobResponse],
            error_mapper=get_model_import_job_error_mapper,
            request_options=request_options,
        )

    async def list_model_import_jobs(
        self,
        *,
        creation_time_after: RFC3339DateTime | None = None,
        creation_time_before: RFC3339DateTime | None = None,
        status_equals: StatusEqualsOrStr | None = None,
        name_contains: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        sort_by: SortByOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListModelImportJobsResponse, ListModelImportJobsErrorBody]:
        """Returns a list of import jobs you've submitted. You can filter the results to return based on one or more
        criteria. For more information, see Import a customized model in the Amazon Bedrock User Guide.

        Args:
            creation_time_after: Return import jobs that were created after the specified time.
            creation_time_before: Return import jobs that were created before the specified time.
            status_equals: Return imported jobs with the specified status.
            name_contains: Return imported jobs only if the job name contains these characters.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            sort_by: The field to sort by in the returned list of imported jobs.
            sort_order: Specifies whether to sort the results in ascending or descending order.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/model-import-jobs"
            ),
            query_params=[
                param[RFC3339DateTime | None]("creationTimeAfter", creation_time_after),
                param[RFC3339DateTime | None]("creationTimeBefore", creation_time_before),
                param[StatusEqualsOrStr | None]("statusEquals", status_equals),
                param[str | None]("nameContains", name_contains),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[SortByOrStr | None]("sortBy", sort_by),
                param[SortOrderOrStr | None]("sortOrder", sort_order),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListModelImportJobsResponse],
            error_mapper=list_model_import_jobs_error_mapper,
            request_options=request_options,
        )
