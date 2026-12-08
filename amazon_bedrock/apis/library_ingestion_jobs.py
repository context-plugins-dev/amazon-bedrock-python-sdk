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
from ..errors.get_data_automation_library_ingestion_job_error import (
    GetDataAutomationLibraryIngestionJobErrorBody,
    get_data_automation_library_ingestion_job_error_mapper,
)
from ..errors.invoke_data_automation_library_ingestion_job_error import (
    InvokeDataAutomationLibraryIngestionJobErrorBody,
    invoke_data_automation_library_ingestion_job_error_mapper,
)
from ..errors.list_data_automation_library_ingestion_jobs_error import (
    ListDataAutomationLibraryIngestionJobsErrorBody,
    list_data_automation_library_ingestion_jobs_error_mapper,
)
from ..models.data_automation_libraries_library_ingestion_jobs_request import (
    DataAutomationLibrariesLibraryIngestionJobsRequest,
    DataAutomationLibrariesLibraryIngestionJobsRequestDict,
)
from ..models.data_automation_libraries_library_ingestion_jobs_request_list_data_automation_library_ingestion_jobs import (
    DataAutomationLibrariesLibraryIngestionJobsRequestListDataAutomationLibraryIngestionJobs,
    DataAutomationLibrariesLibraryIngestionJobsRequestListDataAutomationLibraryIngestionJobsDict,
)
from ..models.get_data_automation_library_ingestion_job_response import GetDataAutomationLibraryIngestionJobResponse
from ..models.invoke_data_automation_library_ingestion_job_response import (
    InvokeDataAutomationLibraryIngestionJobResponse,
)
from ..models.list_data_automation_library_ingestion_jobs_response import ListDataAutomationLibraryIngestionJobsResponse
from ..server.server import Server


class LibraryIngestionJobs:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LibraryIngestionJobsWithRawResponse(client, server, auth)

    def get_data_automation_library_ingestion_job(
        self, library_arn: str, job_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetDataAutomationLibraryIngestionJobResponse:
        """API used to get status of data automation library ingestion job

        Args:
            library_arn: ARN generated at the server side when a DataAutomationLibrary is created
            job_arn: ARN of the DataAutomationLibraryIngestionJob
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockDataAutomationValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_data_automation_library_ingestion_job(
                library_arn, job_arn, request_options=request_options
            ),
        )

    def invoke_data_automation_library_ingestion_job(
        self,
        library_arn: str,
        *,
        body: (
            DataAutomationLibrariesLibraryIngestionJobsRequest
            | DataAutomationLibrariesLibraryIngestionJobsRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> InvokeDataAutomationLibraryIngestionJobResponse:
        """Async API: Invoke data automation library ingestion job

        Args:
            library_arn: ARN generated at the server side when a DataAutomationLibrary is created
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockDataAutomationValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.invoke_data_automation_library_ingestion_job(
                library_arn, body=body, request_options=request_options
            ),
        )

    def list_data_automation_library_ingestion_jobs(
        self,
        library_arn: str,
        *,
        body: (
            DataAutomationLibrariesLibraryIngestionJobsRequestListDataAutomationLibraryIngestionJobs
            | DataAutomationLibrariesLibraryIngestionJobsRequestListDataAutomationLibraryIngestionJobsDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListDataAutomationLibraryIngestionJobsResponse:
        """Lists all data automation library ingestion jobs

        Args:
            library_arn: ARN generated at the server side when a DataAutomationLibrary is created
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockDataAutomationValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_data_automation_library_ingestion_jobs(
                library_arn, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> LibraryIngestionJobsWithRawResponse:
        return self._with_raw_response


class AsyncLibraryIngestionJobs:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLibraryIngestionJobsWithRawResponse(client, server, auth)

    async def get_data_automation_library_ingestion_job(
        self, library_arn: str, job_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetDataAutomationLibraryIngestionJobResponse:
        """API used to get status of data automation library ingestion job

        Args:
            library_arn: ARN generated at the server side when a DataAutomationLibrary is created
            job_arn: ARN of the DataAutomationLibraryIngestionJob
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockDataAutomationValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_data_automation_library_ingestion_job(
                library_arn, job_arn, request_options=request_options
            ),
        )

    async def invoke_data_automation_library_ingestion_job(
        self,
        library_arn: str,
        *,
        body: (
            DataAutomationLibrariesLibraryIngestionJobsRequest
            | DataAutomationLibrariesLibraryIngestionJobsRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> InvokeDataAutomationLibraryIngestionJobResponse:
        """Async API: Invoke data automation library ingestion job

        Args:
            library_arn: ARN generated at the server side when a DataAutomationLibrary is created
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockDataAutomationValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.invoke_data_automation_library_ingestion_job(
                library_arn, body=body, request_options=request_options
            ),
        )

    async def list_data_automation_library_ingestion_jobs(
        self,
        library_arn: str,
        *,
        body: (
            DataAutomationLibrariesLibraryIngestionJobsRequestListDataAutomationLibraryIngestionJobs
            | DataAutomationLibrariesLibraryIngestionJobsRequestListDataAutomationLibraryIngestionJobsDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListDataAutomationLibraryIngestionJobsResponse:
        """Lists all data automation library ingestion jobs

        Args:
            library_arn: ARN generated at the server side when a DataAutomationLibrary is created
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockDataAutomationValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_data_automation_library_ingestion_jobs(
                library_arn, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncLibraryIngestionJobsWithRawResponse:
        return self._with_raw_response


class LibraryIngestionJobsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_data_automation_library_ingestion_job(
        self, library_arn: str, job_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetDataAutomationLibraryIngestionJobResponse, GetDataAutomationLibraryIngestionJobErrorBody]:
        """API used to get status of data automation library ingestion job

        Args:
            library_arn: ARN generated at the server side when a DataAutomationLibrary is created
            job_arn: ARN of the DataAutomationLibraryIngestionJob
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_blueprints_api(
                "/data-automation-libraries/{libraryArn}/library-ingestion-jobs/{jobArn}"
            ),
            path_params=[param[str]("libraryArn", library_arn), param[str]("jobArn", job_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetDataAutomationLibraryIngestionJobResponse],
            error_mapper=get_data_automation_library_ingestion_job_error_mapper,
            request_options=request_options,
        )

    def invoke_data_automation_library_ingestion_job(
        self,
        library_arn: str,
        *,
        body: (
            DataAutomationLibrariesLibraryIngestionJobsRequest
            | DataAutomationLibrariesLibraryIngestionJobsRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[InvokeDataAutomationLibraryIngestionJobResponse, InvokeDataAutomationLibraryIngestionJobErrorBody]:
        """Async API: Invoke data automation library ingestion job

        Args:
            library_arn: ARN generated at the server side when a DataAutomationLibrary is created
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_blueprints_api(
                "/data-automation-libraries/{libraryArn}/library-ingestion-jobs/"
            ),
            path_params=[param[str]("libraryArn", library_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    DataAutomationLibrariesLibraryIngestionJobsRequest
                    | DataAutomationLibrariesLibraryIngestionJobsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[InvokeDataAutomationLibraryIngestionJobResponse],
            error_mapper=invoke_data_automation_library_ingestion_job_error_mapper,
            request_options=request_options,
        )

    def list_data_automation_library_ingestion_jobs(
        self,
        library_arn: str,
        *,
        body: (
            DataAutomationLibrariesLibraryIngestionJobsRequestListDataAutomationLibraryIngestionJobs
            | DataAutomationLibrariesLibraryIngestionJobsRequestListDataAutomationLibraryIngestionJobsDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDataAutomationLibraryIngestionJobsResponse, ListDataAutomationLibraryIngestionJobsErrorBody]:
        """Lists all data automation library ingestion jobs

        Args:
            library_arn: ARN generated at the server side when a DataAutomationLibrary is created
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_blueprints_api(
                "/data-automation-libraries/{libraryArn}/library-ingestion-jobs/"
            ),
            path_params=[param[str]("libraryArn", library_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    DataAutomationLibrariesLibraryIngestionJobsRequestListDataAutomationLibraryIngestionJobs
                    | DataAutomationLibrariesLibraryIngestionJobsRequestListDataAutomationLibraryIngestionJobsDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDataAutomationLibraryIngestionJobsResponse],
            error_mapper=list_data_automation_library_ingestion_jobs_error_mapper,
            request_options=request_options,
        )


class AsyncLibraryIngestionJobsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_data_automation_library_ingestion_job(
        self, library_arn: str, job_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetDataAutomationLibraryIngestionJobResponse, GetDataAutomationLibraryIngestionJobErrorBody]:
        """API used to get status of data automation library ingestion job

        Args:
            library_arn: ARN generated at the server side when a DataAutomationLibrary is created
            job_arn: ARN of the DataAutomationLibraryIngestionJob
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_blueprints_api(
                "/data-automation-libraries/{libraryArn}/library-ingestion-jobs/{jobArn}"
            ),
            path_params=[param[str]("libraryArn", library_arn), param[str]("jobArn", job_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetDataAutomationLibraryIngestionJobResponse],
            error_mapper=get_data_automation_library_ingestion_job_error_mapper,
            request_options=request_options,
        )

    async def invoke_data_automation_library_ingestion_job(
        self,
        library_arn: str,
        *,
        body: (
            DataAutomationLibrariesLibraryIngestionJobsRequest
            | DataAutomationLibrariesLibraryIngestionJobsRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[InvokeDataAutomationLibraryIngestionJobResponse, InvokeDataAutomationLibraryIngestionJobErrorBody]:
        """Async API: Invoke data automation library ingestion job

        Args:
            library_arn: ARN generated at the server side when a DataAutomationLibrary is created
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_blueprints_api(
                "/data-automation-libraries/{libraryArn}/library-ingestion-jobs/"
            ),
            path_params=[param[str]("libraryArn", library_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    DataAutomationLibrariesLibraryIngestionJobsRequest
                    | DataAutomationLibrariesLibraryIngestionJobsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[InvokeDataAutomationLibraryIngestionJobResponse],
            error_mapper=invoke_data_automation_library_ingestion_job_error_mapper,
            request_options=request_options,
        )

    async def list_data_automation_library_ingestion_jobs(
        self,
        library_arn: str,
        *,
        body: (
            DataAutomationLibrariesLibraryIngestionJobsRequestListDataAutomationLibraryIngestionJobs
            | DataAutomationLibrariesLibraryIngestionJobsRequestListDataAutomationLibraryIngestionJobsDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDataAutomationLibraryIngestionJobsResponse, ListDataAutomationLibraryIngestionJobsErrorBody]:
        """Lists all data automation library ingestion jobs

        Args:
            library_arn: ARN generated at the server side when a DataAutomationLibrary is created
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_blueprints_api(
                "/data-automation-libraries/{libraryArn}/library-ingestion-jobs/"
            ),
            path_params=[param[str]("libraryArn", library_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    DataAutomationLibrariesLibraryIngestionJobsRequestListDataAutomationLibraryIngestionJobs
                    | DataAutomationLibrariesLibraryIngestionJobsRequestListDataAutomationLibraryIngestionJobsDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDataAutomationLibraryIngestionJobsResponse],
            error_mapper=list_data_automation_library_ingestion_jobs_error_mapper,
            request_options=request_options,
        )
