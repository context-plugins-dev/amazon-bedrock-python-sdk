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
from ..errors.create_model_copy_job_error import CreateModelCopyJobErrorBody, create_model_copy_job_error_mapper
from ..errors.get_model_copy_job_error import GetModelCopyJobErrorBody, get_model_copy_job_error_mapper
from ..errors.list_model_copy_jobs_error import ListModelCopyJobsErrorBody, list_model_copy_jobs_error_mapper
from ..models.create_model_copy_job_response import CreateModelCopyJobResponse
from ..models.enums.sort_by import SortByOrStr
from ..models.enums.sort_order import SortOrderOrStr
from ..models.enums.status_equals import StatusEqualsOrStr
from ..models.get_model_copy_job_response import GetModelCopyJobResponse
from ..models.list_model_copy_jobs_response import ListModelCopyJobsResponse
from ..models.model_copy_jobs_request import ModelCopyJobsRequest, ModelCopyJobsRequestDict
from ..server.server import Server


class ModelCopyJobs:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ModelCopyJobsWithRawResponse(client, server, auth)

    def create_model_copy_job(
        self,
        *,
        body: ModelCopyJobsRequest | ModelCopyJobsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateModelCopyJobResponse:
        """Copies a model to another region so that it can be used there. For more information, see Copy models to be
        used in other regions in the Amazon Bedrock User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException TooManyTagsException
                ``error`` is ``TooManyTagsException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_model_copy_job(body=body, request_options=request_options))

    def get_model_copy_job(
        self, job_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetModelCopyJobResponse:
        """Retrieves information about a model copy job. For more information, see Copy models to be used in other
        regions in the Amazon Bedrock User Guide.

        Args:
            job_arn: The Amazon Resource Name (ARN) of the model copy job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_model_copy_job(job_arn, request_options=request_options))

    def list_model_copy_jobs(
        self,
        *,
        creation_time_after: RFC3339DateTime | None = None,
        creation_time_before: RFC3339DateTime | None = None,
        status_equals: StatusEqualsOrStr | None = None,
        source_account_equals: str | None = None,
        source_model_arn_equals: str | None = None,
        output_model_name_contains: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        sort_by: SortByOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListModelCopyJobsResponse:
        """Returns a list of model copy jobs that you have submitted. You can filter the jobs to return based on one or
        more criteria. For more information, see Copy models to be used in other regions in the Amazon Bedrock User
        Guide.

        Args:
            creation_time_after: Filters for model copy jobs created after the specified time.
            creation_time_before: Filters for model copy jobs created before the specified time.
            status_equals: Filters for model copy jobs whose status matches the value that you specify.
            source_account_equals: Filters for model copy jobs in which the account that the source model belongs to is
                equal to the value that you specify.
            source_model_arn_equals: Filters for model copy jobs in which the Amazon Resource Name (ARN) of the source
                model to is equal to the value that you specify.
            output_model_name_contains: Filters for model copy jobs in which the name of the copied model contains the
                string that you specify.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            sort_by: The field to sort by in the returned list of model copy jobs.
            sort_order: Specifies whether to sort the results in ascending or descending order.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_model_copy_jobs(
                creation_time_after=creation_time_after,
                creation_time_before=creation_time_before,
                status_equals=status_equals,
                source_account_equals=source_account_equals,
                source_model_arn_equals=source_model_arn_equals,
                output_model_name_contains=output_model_name_contains,
                max_results=max_results,
                next_token=next_token,
                sort_by=sort_by,
                sort_order=sort_order,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> ModelCopyJobsWithRawResponse:
        return self._with_raw_response


class AsyncModelCopyJobs:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncModelCopyJobsWithRawResponse(client, server, auth)

    async def create_model_copy_job(
        self,
        *,
        body: ModelCopyJobsRequest | ModelCopyJobsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateModelCopyJobResponse:
        """Copies a model to another region so that it can be used there. For more information, see Copy models to be
        used in other regions in the Amazon Bedrock User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException TooManyTagsException
                ``error`` is ``TooManyTagsException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.create_model_copy_job(body=body, request_options=request_options))

    async def get_model_copy_job(
        self, job_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetModelCopyJobResponse:
        """Retrieves information about a model copy job. For more information, see Copy models to be used in other
        regions in the Amazon Bedrock User Guide.

        Args:
            job_arn: The Amazon Resource Name (ARN) of the model copy job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_model_copy_job(job_arn, request_options=request_options))

    async def list_model_copy_jobs(
        self,
        *,
        creation_time_after: RFC3339DateTime | None = None,
        creation_time_before: RFC3339DateTime | None = None,
        status_equals: StatusEqualsOrStr | None = None,
        source_account_equals: str | None = None,
        source_model_arn_equals: str | None = None,
        output_model_name_contains: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        sort_by: SortByOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListModelCopyJobsResponse:
        """Returns a list of model copy jobs that you have submitted. You can filter the jobs to return based on one or
        more criteria. For more information, see Copy models to be used in other regions in the Amazon Bedrock User
        Guide.

        Args:
            creation_time_after: Filters for model copy jobs created after the specified time.
            creation_time_before: Filters for model copy jobs created before the specified time.
            status_equals: Filters for model copy jobs whose status matches the value that you specify.
            source_account_equals: Filters for model copy jobs in which the account that the source model belongs to is
                equal to the value that you specify.
            source_model_arn_equals: Filters for model copy jobs in which the Amazon Resource Name (ARN) of the source
                model to is equal to the value that you specify.
            output_model_name_contains: Filters for model copy jobs in which the name of the copied model contains the
                string that you specify.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            sort_by: The field to sort by in the returned list of model copy jobs.
            sort_order: Specifies whether to sort the results in ascending or descending order.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_model_copy_jobs(
                creation_time_after=creation_time_after,
                creation_time_before=creation_time_before,
                status_equals=status_equals,
                source_account_equals=source_account_equals,
                source_model_arn_equals=source_model_arn_equals,
                output_model_name_contains=output_model_name_contains,
                max_results=max_results,
                next_token=next_token,
                sort_by=sort_by,
                sort_order=sort_order,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncModelCopyJobsWithRawResponse:
        return self._with_raw_response


class ModelCopyJobsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_model_copy_job(
        self,
        *,
        body: ModelCopyJobsRequest | ModelCopyJobsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateModelCopyJobResponse, CreateModelCopyJobErrorBody]:
        """Copies a model to another region so that it can be used there. For more information, see Copy models to be
        used in other regions in the Amazon Bedrock User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api("/model-copy-jobs"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ModelCopyJobsRequest | ModelCopyJobsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateModelCopyJobResponse],
            error_mapper=create_model_copy_job_error_mapper,
            request_options=request_options,
        )

    def get_model_copy_job(
        self, job_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetModelCopyJobResponse, GetModelCopyJobErrorBody]:
        """Retrieves information about a model copy job. For more information, see Copy models to be used in other
        regions in the Amazon Bedrock User Guide.

        Args:
            job_arn: The Amazon Resource Name (ARN) of the model copy job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/model-copy-jobs/{jobArn}"
            ),
            path_params=[param[str]("jobArn", job_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetModelCopyJobResponse],
            error_mapper=get_model_copy_job_error_mapper,
            request_options=request_options,
        )

    def list_model_copy_jobs(
        self,
        *,
        creation_time_after: RFC3339DateTime | None = None,
        creation_time_before: RFC3339DateTime | None = None,
        status_equals: StatusEqualsOrStr | None = None,
        source_account_equals: str | None = None,
        source_model_arn_equals: str | None = None,
        output_model_name_contains: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        sort_by: SortByOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListModelCopyJobsResponse, ListModelCopyJobsErrorBody]:
        """Returns a list of model copy jobs that you have submitted. You can filter the jobs to return based on one or
        more criteria. For more information, see Copy models to be used in other regions in the Amazon Bedrock User
        Guide.

        Args:
            creation_time_after: Filters for model copy jobs created after the specified time.
            creation_time_before: Filters for model copy jobs created before the specified time.
            status_equals: Filters for model copy jobs whose status matches the value that you specify.
            source_account_equals: Filters for model copy jobs in which the account that the source model belongs to is
                equal to the value that you specify.
            source_model_arn_equals: Filters for model copy jobs in which the Amazon Resource Name (ARN) of the source
                model to is equal to the value that you specify.
            output_model_name_contains: Filters for model copy jobs in which the name of the copied model contains the
                string that you specify.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            sort_by: The field to sort by in the returned list of model copy jobs.
            sort_order: Specifies whether to sort the results in ascending or descending order.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api("/model-copy-jobs"),
            query_params=[
                param[RFC3339DateTime | None]("creationTimeAfter", creation_time_after),
                param[RFC3339DateTime | None]("creationTimeBefore", creation_time_before),
                param[StatusEqualsOrStr | None]("statusEquals", status_equals),
                param[str | None]("sourceAccountEquals", source_account_equals),
                param[str | None]("sourceModelArnEquals", source_model_arn_equals),
                param[str | None]("outputModelNameContains", output_model_name_contains),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[SortByOrStr | None]("sortBy", sort_by),
                param[SortOrderOrStr | None]("sortOrder", sort_order),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListModelCopyJobsResponse],
            error_mapper=list_model_copy_jobs_error_mapper,
            request_options=request_options,
        )


class AsyncModelCopyJobsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_model_copy_job(
        self,
        *,
        body: ModelCopyJobsRequest | ModelCopyJobsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateModelCopyJobResponse, CreateModelCopyJobErrorBody]:
        """Copies a model to another region so that it can be used there. For more information, see Copy models to be
        used in other regions in the Amazon Bedrock User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api("/model-copy-jobs"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ModelCopyJobsRequest | ModelCopyJobsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateModelCopyJobResponse],
            error_mapper=create_model_copy_job_error_mapper,
            request_options=request_options,
        )

    async def get_model_copy_job(
        self, job_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetModelCopyJobResponse, GetModelCopyJobErrorBody]:
        """Retrieves information about a model copy job. For more information, see Copy models to be used in other
        regions in the Amazon Bedrock User Guide.

        Args:
            job_arn: The Amazon Resource Name (ARN) of the model copy job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/model-copy-jobs/{jobArn}"
            ),
            path_params=[param[str]("jobArn", job_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetModelCopyJobResponse],
            error_mapper=get_model_copy_job_error_mapper,
            request_options=request_options,
        )

    async def list_model_copy_jobs(
        self,
        *,
        creation_time_after: RFC3339DateTime | None = None,
        creation_time_before: RFC3339DateTime | None = None,
        status_equals: StatusEqualsOrStr | None = None,
        source_account_equals: str | None = None,
        source_model_arn_equals: str | None = None,
        output_model_name_contains: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        sort_by: SortByOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListModelCopyJobsResponse, ListModelCopyJobsErrorBody]:
        """Returns a list of model copy jobs that you have submitted. You can filter the jobs to return based on one or
        more criteria. For more information, see Copy models to be used in other regions in the Amazon Bedrock User
        Guide.

        Args:
            creation_time_after: Filters for model copy jobs created after the specified time.
            creation_time_before: Filters for model copy jobs created before the specified time.
            status_equals: Filters for model copy jobs whose status matches the value that you specify.
            source_account_equals: Filters for model copy jobs in which the account that the source model belongs to is
                equal to the value that you specify.
            source_model_arn_equals: Filters for model copy jobs in which the Amazon Resource Name (ARN) of the source
                model to is equal to the value that you specify.
            output_model_name_contains: Filters for model copy jobs in which the name of the copied model contains the
                string that you specify.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            sort_by: The field to sort by in the returned list of model copy jobs.
            sort_order: Specifies whether to sort the results in ascending or descending order.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api("/model-copy-jobs"),
            query_params=[
                param[RFC3339DateTime | None]("creationTimeAfter", creation_time_after),
                param[RFC3339DateTime | None]("creationTimeBefore", creation_time_before),
                param[StatusEqualsOrStr | None]("statusEquals", status_equals),
                param[str | None]("sourceAccountEquals", source_account_equals),
                param[str | None]("sourceModelArnEquals", source_model_arn_equals),
                param[str | None]("outputModelNameContains", output_model_name_contains),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[SortByOrStr | None]("sortBy", sort_by),
                param[SortOrderOrStr | None]("sortOrder", sort_order),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListModelCopyJobsResponse],
            error_mapper=list_model_copy_jobs_error_mapper,
            request_options=request_options,
        )
