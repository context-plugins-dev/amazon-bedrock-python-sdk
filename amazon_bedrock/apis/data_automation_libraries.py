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
from ..errors.create_data_automation_library_error import (
    CreateDataAutomationLibraryErrorBody,
    create_data_automation_library_error_mapper,
)
from ..errors.delete_data_automation_library_error import (
    DeleteDataAutomationLibraryErrorBody,
    delete_data_automation_library_error_mapper,
)
from ..errors.get_data_automation_library_error import (
    GetDataAutomationLibraryErrorBody,
    get_data_automation_library_error_mapper,
)
from ..errors.list_data_automation_libraries_error import (
    ListDataAutomationLibrariesErrorBody,
    list_data_automation_libraries_error_mapper,
)
from ..errors.update_data_automation_library_error import (
    UpdateDataAutomationLibraryErrorBody,
    update_data_automation_library_error_mapper,
)
from ..models.create_data_automation_library_response import CreateDataAutomationLibraryResponse
from ..models.data_automation_libraries_request import (
    DataAutomationLibrariesRequest,
    DataAutomationLibrariesRequestDict,
)
from ..models.data_automation_libraries_request_list_data_automation_libraries import (
    DataAutomationLibrariesRequestListDataAutomationLibraries,
    DataAutomationLibrariesRequestListDataAutomationLibrariesDict,
)
from ..models.data_automation_libraries_request_update_data_automation_library import (
    DataAutomationLibrariesRequestUpdateDataAutomationLibrary,
    DataAutomationLibrariesRequestUpdateDataAutomationLibraryDict,
)
from ..models.delete_data_automation_library_response import DeleteDataAutomationLibraryResponse
from ..models.get_data_automation_library_response import GetDataAutomationLibraryResponse
from ..models.list_data_automation_libraries_response import ListDataAutomationLibrariesResponse
from ..models.update_data_automation_library_response import UpdateDataAutomationLibraryResponse
from ..server.server import Server


class DataAutomationLibraries:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DataAutomationLibrariesWithRawResponse(client, server, auth)

    def create_data_automation_library(
        self,
        *,
        body: DataAutomationLibrariesRequest | DataAutomationLibrariesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateDataAutomationLibraryResponse:
        """Creates an Amazon Bedrock Data Automation Library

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
            self._with_raw_response.create_data_automation_library(body=body, request_options=request_options)
        )

    def delete_data_automation_library(
        self, library_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteDataAutomationLibraryResponse:
        """Deletes an existing Amazon Bedrock Data Automation Library

        Args:
            library_arn: ARN generated at the server side when a DataAutomationLibrary is created
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``BedrockDataAutomationValidationException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_data_automation_library(library_arn, request_options=request_options)
        )

    def get_data_automation_library(
        self, library_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetDataAutomationLibraryResponse:
        """Gets an existing Amazon Bedrock Data Automation Library

        Args:
            library_arn: ARN generated at the server side when a DataAutomationLibrary is created
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockDataAutomationValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_data_automation_library(library_arn, request_options=request_options))

    def list_data_automation_libraries(
        self,
        *,
        body: (
            DataAutomationLibrariesRequestListDataAutomationLibraries
            | DataAutomationLibrariesRequestListDataAutomationLibrariesDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListDataAutomationLibrariesResponse:
        """Lists all existing Amazon Bedrock Data Automation Libraries

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BedrockDataAutomationValidationException | AccessDeniedException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_data_automation_libraries(body=body, request_options=request_options)
        )

    def update_data_automation_library(
        self,
        library_arn: str,
        *,
        body: (
            DataAutomationLibrariesRequestUpdateDataAutomationLibrary
            | DataAutomationLibrariesRequestUpdateDataAutomationLibraryDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateDataAutomationLibraryResponse:
        """Updates an existing Amazon Bedrock Data Automation Library

        Args:
            library_arn: ARN generated at the server side when a DataAutomationLibrary is created
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``BedrockDataAutomationValidationException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.update_data_automation_library(
                library_arn, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> DataAutomationLibrariesWithRawResponse:
        return self._with_raw_response


class AsyncDataAutomationLibraries:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDataAutomationLibrariesWithRawResponse(client, server, auth)

    async def create_data_automation_library(
        self,
        *,
        body: DataAutomationLibrariesRequest | DataAutomationLibrariesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateDataAutomationLibraryResponse:
        """Creates an Amazon Bedrock Data Automation Library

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
            await self._with_raw_response.create_data_automation_library(body=body, request_options=request_options)
        )

    async def delete_data_automation_library(
        self, library_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteDataAutomationLibraryResponse:
        """Deletes an existing Amazon Bedrock Data Automation Library

        Args:
            library_arn: ARN generated at the server side when a DataAutomationLibrary is created
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``BedrockDataAutomationValidationException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_data_automation_library(library_arn, request_options=request_options)
        )

    async def get_data_automation_library(
        self, library_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetDataAutomationLibraryResponse:
        """Gets an existing Amazon Bedrock Data Automation Library

        Args:
            library_arn: ARN generated at the server side when a DataAutomationLibrary is created
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockDataAutomationValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_data_automation_library(library_arn, request_options=request_options)
        )

    async def list_data_automation_libraries(
        self,
        *,
        body: (
            DataAutomationLibrariesRequestListDataAutomationLibraries
            | DataAutomationLibrariesRequestListDataAutomationLibrariesDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListDataAutomationLibrariesResponse:
        """Lists all existing Amazon Bedrock Data Automation Libraries

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BedrockDataAutomationValidationException | AccessDeniedException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_data_automation_libraries(body=body, request_options=request_options)
        )

    async def update_data_automation_library(
        self,
        library_arn: str,
        *,
        body: (
            DataAutomationLibrariesRequestUpdateDataAutomationLibrary
            | DataAutomationLibrariesRequestUpdateDataAutomationLibraryDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateDataAutomationLibraryResponse:
        """Updates an existing Amazon Bedrock Data Automation Library

        Args:
            library_arn: ARN generated at the server side when a DataAutomationLibrary is created
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``BedrockDataAutomationValidationException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_data_automation_library(
                library_arn, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncDataAutomationLibrariesWithRawResponse:
        return self._with_raw_response


class DataAutomationLibrariesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_data_automation_library(
        self,
        *,
        body: DataAutomationLibrariesRequest | DataAutomationLibrariesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDataAutomationLibraryResponse, CreateDataAutomationLibraryErrorBody]:
        """Creates an Amazon Bedrock Data Automation Library

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_blueprints_api("/data-automation-libraries/"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DataAutomationLibrariesRequest | DataAutomationLibrariesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateDataAutomationLibraryResponse],
            error_mapper=create_data_automation_library_error_mapper,
            request_options=request_options,
        )

    def delete_data_automation_library(
        self, library_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteDataAutomationLibraryResponse, DeleteDataAutomationLibraryErrorBody]:
        """Deletes an existing Amazon Bedrock Data Automation Library

        Args:
            library_arn: ARN generated at the server side when a DataAutomationLibrary is created
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_blueprints_api("/data-automation-libraries/{libraryArn}/"),
            path_params=[param[str]("libraryArn", library_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteDataAutomationLibraryResponse],
            error_mapper=delete_data_automation_library_error_mapper,
            request_options=request_options,
        )

    def get_data_automation_library(
        self, library_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetDataAutomationLibraryResponse, GetDataAutomationLibraryErrorBody]:
        """Gets an existing Amazon Bedrock Data Automation Library

        Args:
            library_arn: ARN generated at the server side when a DataAutomationLibrary is created
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_blueprints_api("/data-automation-libraries/{libraryArn}/"),
            path_params=[param[str]("libraryArn", library_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetDataAutomationLibraryResponse],
            error_mapper=get_data_automation_library_error_mapper,
            request_options=request_options,
        )

    def list_data_automation_libraries(
        self,
        *,
        body: (
            DataAutomationLibrariesRequestListDataAutomationLibraries
            | DataAutomationLibrariesRequestListDataAutomationLibrariesDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDataAutomationLibrariesResponse, ListDataAutomationLibrariesErrorBody]:
        """Lists all existing Amazon Bedrock Data Automation Libraries

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_blueprints_api("/data-automation-libraries/"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    DataAutomationLibrariesRequestListDataAutomationLibraries
                    | DataAutomationLibrariesRequestListDataAutomationLibrariesDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDataAutomationLibrariesResponse],
            error_mapper=list_data_automation_libraries_error_mapper,
            request_options=request_options,
        )

    def update_data_automation_library(
        self,
        library_arn: str,
        *,
        body: (
            DataAutomationLibrariesRequestUpdateDataAutomationLibrary
            | DataAutomationLibrariesRequestUpdateDataAutomationLibraryDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDataAutomationLibraryResponse, UpdateDataAutomationLibraryErrorBody]:
        """Updates an existing Amazon Bedrock Data Automation Library

        Args:
            library_arn: ARN generated at the server side when a DataAutomationLibrary is created
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_blueprints_api("/data-automation-libraries/{libraryArn}/"),
            path_params=[param[str]("libraryArn", library_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    DataAutomationLibrariesRequestUpdateDataAutomationLibrary
                    | DataAutomationLibrariesRequestUpdateDataAutomationLibraryDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateDataAutomationLibraryResponse],
            error_mapper=update_data_automation_library_error_mapper,
            request_options=request_options,
        )


class AsyncDataAutomationLibrariesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_data_automation_library(
        self,
        *,
        body: DataAutomationLibrariesRequest | DataAutomationLibrariesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDataAutomationLibraryResponse, CreateDataAutomationLibraryErrorBody]:
        """Creates an Amazon Bedrock Data Automation Library

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_blueprints_api("/data-automation-libraries/"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DataAutomationLibrariesRequest | DataAutomationLibrariesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateDataAutomationLibraryResponse],
            error_mapper=create_data_automation_library_error_mapper,
            request_options=request_options,
        )

    async def delete_data_automation_library(
        self, library_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteDataAutomationLibraryResponse, DeleteDataAutomationLibraryErrorBody]:
        """Deletes an existing Amazon Bedrock Data Automation Library

        Args:
            library_arn: ARN generated at the server side when a DataAutomationLibrary is created
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_blueprints_api("/data-automation-libraries/{libraryArn}/"),
            path_params=[param[str]("libraryArn", library_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteDataAutomationLibraryResponse],
            error_mapper=delete_data_automation_library_error_mapper,
            request_options=request_options,
        )

    async def get_data_automation_library(
        self, library_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetDataAutomationLibraryResponse, GetDataAutomationLibraryErrorBody]:
        """Gets an existing Amazon Bedrock Data Automation Library

        Args:
            library_arn: ARN generated at the server side when a DataAutomationLibrary is created
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_blueprints_api("/data-automation-libraries/{libraryArn}/"),
            path_params=[param[str]("libraryArn", library_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetDataAutomationLibraryResponse],
            error_mapper=get_data_automation_library_error_mapper,
            request_options=request_options,
        )

    async def list_data_automation_libraries(
        self,
        *,
        body: (
            DataAutomationLibrariesRequestListDataAutomationLibraries
            | DataAutomationLibrariesRequestListDataAutomationLibrariesDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDataAutomationLibrariesResponse, ListDataAutomationLibrariesErrorBody]:
        """Lists all existing Amazon Bedrock Data Automation Libraries

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_blueprints_api("/data-automation-libraries/"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    DataAutomationLibrariesRequestListDataAutomationLibraries
                    | DataAutomationLibrariesRequestListDataAutomationLibrariesDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDataAutomationLibrariesResponse],
            error_mapper=list_data_automation_libraries_error_mapper,
            request_options=request_options,
        )

    async def update_data_automation_library(
        self,
        library_arn: str,
        *,
        body: (
            DataAutomationLibrariesRequestUpdateDataAutomationLibrary
            | DataAutomationLibrariesRequestUpdateDataAutomationLibraryDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDataAutomationLibraryResponse, UpdateDataAutomationLibraryErrorBody]:
        """Updates an existing Amazon Bedrock Data Automation Library

        Args:
            library_arn: ARN generated at the server side when a DataAutomationLibrary is created
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_blueprints_api("/data-automation-libraries/{libraryArn}/"),
            path_params=[param[str]("libraryArn", library_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    DataAutomationLibrariesRequestUpdateDataAutomationLibrary
                    | DataAutomationLibrariesRequestUpdateDataAutomationLibraryDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateDataAutomationLibraryResponse],
            error_mapper=update_data_automation_library_error_mapper,
            request_options=request_options,
        )
