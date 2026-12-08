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
from ..errors.create_data_automation_project_error import (
    CreateDataAutomationProjectErrorBody,
    create_data_automation_project_error_mapper,
)
from ..errors.delete_data_automation_project_error import (
    DeleteDataAutomationProjectErrorBody,
    delete_data_automation_project_error_mapper,
)
from ..errors.get_data_automation_project_error import (
    GetDataAutomationProjectErrorBody,
    get_data_automation_project_error_mapper,
)
from ..errors.list_data_automation_projects_error import (
    ListDataAutomationProjectsErrorBody,
    list_data_automation_projects_error_mapper,
)
from ..errors.update_data_automation_project_error import (
    UpdateDataAutomationProjectErrorBody,
    update_data_automation_project_error_mapper,
)
from ..models.create_data_automation_project_response import CreateDataAutomationProjectResponse
from ..models.data_automation_projects_request import DataAutomationProjectsRequest, DataAutomationProjectsRequestDict
from ..models.data_automation_projects_request_get_data_automation_project import (
    DataAutomationProjectsRequestGetDataAutomationProject,
    DataAutomationProjectsRequestGetDataAutomationProjectDict,
)
from ..models.data_automation_projects_request_list_data_automation_projects import (
    DataAutomationProjectsRequestListDataAutomationProjects,
    DataAutomationProjectsRequestListDataAutomationProjectsDict,
)
from ..models.data_automation_projects_request_update_data_automation_project import (
    DataAutomationProjectsRequestUpdateDataAutomationProject,
    DataAutomationProjectsRequestUpdateDataAutomationProjectDict,
)
from ..models.delete_data_automation_project_response import DeleteDataAutomationProjectResponse
from ..models.get_data_automation_project_response import GetDataAutomationProjectResponse
from ..models.list_data_automation_projects_response import ListDataAutomationProjectsResponse
from ..models.update_data_automation_project_response import UpdateDataAutomationProjectResponse
from ..server.server import Server


class DataAutomationProjects:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DataAutomationProjectsWithRawResponse(client, server, auth)

    def create_data_automation_project(
        self,
        *,
        body: DataAutomationProjectsRequest | DataAutomationProjectsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateDataAutomationProjectResponse:
        """Creates an Amazon Bedrock Data Automation Project

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``BedrockDataAutomationValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.create_data_automation_project(body=body, request_options=request_options)
        )

    def delete_data_automation_project(
        self, project_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteDataAutomationProjectResponse:
        """Deletes an existing Amazon Bedrock Data Automation Project

        Args:
            project_arn: ARN generated at the server side when a DataAutomationProject is created
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockDataAutomationValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_data_automation_project(project_arn, request_options=request_options)
        )

    def get_data_automation_project(
        self,
        project_arn: str,
        *,
        body: (
            DataAutomationProjectsRequestGetDataAutomationProject
            | DataAutomationProjectsRequestGetDataAutomationProjectDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetDataAutomationProjectResponse:
        """Gets an existing Amazon Bedrock Data Automation Project

        Args:
            project_arn: ARN generated at the server side when a DataAutomationProject is created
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
            self._with_raw_response.get_data_automation_project(project_arn, body=body, request_options=request_options)
        )

    def list_data_automation_projects(
        self,
        *,
        body: (
            DataAutomationProjectsRequestListDataAutomationProjects
            | DataAutomationProjectsRequestListDataAutomationProjectsDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListDataAutomationProjectsResponse:
        """Lists all existing Amazon Bedrock Data Automation Projects

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockDataAutomationValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.list_data_automation_projects(body=body, request_options=request_options))

    def update_data_automation_project(
        self,
        project_arn: str,
        *,
        body: (
            DataAutomationProjectsRequestUpdateDataAutomationProject
            | DataAutomationProjectsRequestUpdateDataAutomationProjectDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateDataAutomationProjectResponse:
        """Updates an existing Amazon Bedrock Data Automation Project

        Args:
            project_arn: ARN generated at the server side when a DataAutomationProject is created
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
            self._with_raw_response.update_data_automation_project(
                project_arn, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> DataAutomationProjectsWithRawResponse:
        return self._with_raw_response


class AsyncDataAutomationProjects:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDataAutomationProjectsWithRawResponse(client, server, auth)

    async def create_data_automation_project(
        self,
        *,
        body: DataAutomationProjectsRequest | DataAutomationProjectsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateDataAutomationProjectResponse:
        """Creates an Amazon Bedrock Data Automation Project

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``BedrockDataAutomationValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_data_automation_project(body=body, request_options=request_options)
        )

    async def delete_data_automation_project(
        self, project_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteDataAutomationProjectResponse:
        """Deletes an existing Amazon Bedrock Data Automation Project

        Args:
            project_arn: ARN generated at the server side when a DataAutomationProject is created
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockDataAutomationValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_data_automation_project(project_arn, request_options=request_options)
        )

    async def get_data_automation_project(
        self,
        project_arn: str,
        *,
        body: (
            DataAutomationProjectsRequestGetDataAutomationProject
            | DataAutomationProjectsRequestGetDataAutomationProjectDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetDataAutomationProjectResponse:
        """Gets an existing Amazon Bedrock Data Automation Project

        Args:
            project_arn: ARN generated at the server side when a DataAutomationProject is created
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
            await self._with_raw_response.get_data_automation_project(
                project_arn, body=body, request_options=request_options
            ),
        )

    async def list_data_automation_projects(
        self,
        *,
        body: (
            DataAutomationProjectsRequestListDataAutomationProjects
            | DataAutomationProjectsRequestListDataAutomationProjectsDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListDataAutomationProjectsResponse:
        """Lists all existing Amazon Bedrock Data Automation Projects

        Args:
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
            await self._with_raw_response.list_data_automation_projects(body=body, request_options=request_options)
        )

    async def update_data_automation_project(
        self,
        project_arn: str,
        *,
        body: (
            DataAutomationProjectsRequestUpdateDataAutomationProject
            | DataAutomationProjectsRequestUpdateDataAutomationProjectDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateDataAutomationProjectResponse:
        """Updates an existing Amazon Bedrock Data Automation Project

        Args:
            project_arn: ARN generated at the server side when a DataAutomationProject is created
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
            await self._with_raw_response.update_data_automation_project(
                project_arn, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncDataAutomationProjectsWithRawResponse:
        return self._with_raw_response


class DataAutomationProjectsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_data_automation_project(
        self,
        *,
        body: DataAutomationProjectsRequest | DataAutomationProjectsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDataAutomationProjectResponse, CreateDataAutomationProjectErrorBody]:
        """Creates an Amazon Bedrock Data Automation Project

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_blueprints_api("/data-automation-projects/"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DataAutomationProjectsRequest | DataAutomationProjectsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateDataAutomationProjectResponse],
            error_mapper=create_data_automation_project_error_mapper,
            request_options=request_options,
        )

    def delete_data_automation_project(
        self, project_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteDataAutomationProjectResponse, DeleteDataAutomationProjectErrorBody]:
        """Deletes an existing Amazon Bedrock Data Automation Project

        Args:
            project_arn: ARN generated at the server side when a DataAutomationProject is created
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_blueprints_api("/data-automation-projects/{projectArn}/"),
            path_params=[param[str]("projectArn", project_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteDataAutomationProjectResponse],
            error_mapper=delete_data_automation_project_error_mapper,
            request_options=request_options,
        )

    def get_data_automation_project(
        self,
        project_arn: str,
        *,
        body: (
            DataAutomationProjectsRequestGetDataAutomationProject
            | DataAutomationProjectsRequestGetDataAutomationProjectDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetDataAutomationProjectResponse, GetDataAutomationProjectErrorBody]:
        """Gets an existing Amazon Bedrock Data Automation Project

        Args:
            project_arn: ARN generated at the server side when a DataAutomationProject is created
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_blueprints_api("/data-automation-projects/{projectArn}/"),
            path_params=[param[str]("projectArn", project_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    DataAutomationProjectsRequestGetDataAutomationProject
                    | DataAutomationProjectsRequestGetDataAutomationProjectDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetDataAutomationProjectResponse],
            error_mapper=get_data_automation_project_error_mapper,
            request_options=request_options,
        )

    def list_data_automation_projects(
        self,
        *,
        body: (
            DataAutomationProjectsRequestListDataAutomationProjects
            | DataAutomationProjectsRequestListDataAutomationProjectsDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDataAutomationProjectsResponse, ListDataAutomationProjectsErrorBody]:
        """Lists all existing Amazon Bedrock Data Automation Projects

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_blueprints_api("/data-automation-projects/"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    DataAutomationProjectsRequestListDataAutomationProjects
                    | DataAutomationProjectsRequestListDataAutomationProjectsDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDataAutomationProjectsResponse],
            error_mapper=list_data_automation_projects_error_mapper,
            request_options=request_options,
        )

    def update_data_automation_project(
        self,
        project_arn: str,
        *,
        body: (
            DataAutomationProjectsRequestUpdateDataAutomationProject
            | DataAutomationProjectsRequestUpdateDataAutomationProjectDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDataAutomationProjectResponse, UpdateDataAutomationProjectErrorBody]:
        """Updates an existing Amazon Bedrock Data Automation Project

        Args:
            project_arn: ARN generated at the server side when a DataAutomationProject is created
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_blueprints_api("/data-automation-projects/{projectArn}/"),
            path_params=[param[str]("projectArn", project_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    DataAutomationProjectsRequestUpdateDataAutomationProject
                    | DataAutomationProjectsRequestUpdateDataAutomationProjectDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateDataAutomationProjectResponse],
            error_mapper=update_data_automation_project_error_mapper,
            request_options=request_options,
        )


class AsyncDataAutomationProjectsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_data_automation_project(
        self,
        *,
        body: DataAutomationProjectsRequest | DataAutomationProjectsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDataAutomationProjectResponse, CreateDataAutomationProjectErrorBody]:
        """Creates an Amazon Bedrock Data Automation Project

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_blueprints_api("/data-automation-projects/"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DataAutomationProjectsRequest | DataAutomationProjectsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateDataAutomationProjectResponse],
            error_mapper=create_data_automation_project_error_mapper,
            request_options=request_options,
        )

    async def delete_data_automation_project(
        self, project_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteDataAutomationProjectResponse, DeleteDataAutomationProjectErrorBody]:
        """Deletes an existing Amazon Bedrock Data Automation Project

        Args:
            project_arn: ARN generated at the server side when a DataAutomationProject is created
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_blueprints_api("/data-automation-projects/{projectArn}/"),
            path_params=[param[str]("projectArn", project_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteDataAutomationProjectResponse],
            error_mapper=delete_data_automation_project_error_mapper,
            request_options=request_options,
        )

    async def get_data_automation_project(
        self,
        project_arn: str,
        *,
        body: (
            DataAutomationProjectsRequestGetDataAutomationProject
            | DataAutomationProjectsRequestGetDataAutomationProjectDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetDataAutomationProjectResponse, GetDataAutomationProjectErrorBody]:
        """Gets an existing Amazon Bedrock Data Automation Project

        Args:
            project_arn: ARN generated at the server side when a DataAutomationProject is created
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_blueprints_api("/data-automation-projects/{projectArn}/"),
            path_params=[param[str]("projectArn", project_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    DataAutomationProjectsRequestGetDataAutomationProject
                    | DataAutomationProjectsRequestGetDataAutomationProjectDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetDataAutomationProjectResponse],
            error_mapper=get_data_automation_project_error_mapper,
            request_options=request_options,
        )

    async def list_data_automation_projects(
        self,
        *,
        body: (
            DataAutomationProjectsRequestListDataAutomationProjects
            | DataAutomationProjectsRequestListDataAutomationProjectsDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDataAutomationProjectsResponse, ListDataAutomationProjectsErrorBody]:
        """Lists all existing Amazon Bedrock Data Automation Projects

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_blueprints_api("/data-automation-projects/"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    DataAutomationProjectsRequestListDataAutomationProjects
                    | DataAutomationProjectsRequestListDataAutomationProjectsDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDataAutomationProjectsResponse],
            error_mapper=list_data_automation_projects_error_mapper,
            request_options=request_options,
        )

    async def update_data_automation_project(
        self,
        project_arn: str,
        *,
        body: (
            DataAutomationProjectsRequestUpdateDataAutomationProject
            | DataAutomationProjectsRequestUpdateDataAutomationProjectDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDataAutomationProjectResponse, UpdateDataAutomationProjectErrorBody]:
        """Updates an existing Amazon Bedrock Data Automation Project

        Args:
            project_arn: ARN generated at the server side when a DataAutomationProject is created
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_blueprints_api("/data-automation-projects/{projectArn}/"),
            path_params=[param[str]("projectArn", project_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    DataAutomationProjectsRequestUpdateDataAutomationProject
                    | DataAutomationProjectsRequestUpdateDataAutomationProjectDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateDataAutomationProjectResponse],
            error_mapper=update_data_automation_project_error_mapper,
            request_options=request_options,
        )
