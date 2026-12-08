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
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_blueprint_error import CreateBlueprintErrorBody, create_blueprint_error_mapper
from ..errors.delete_blueprint_error import DeleteBlueprintErrorBody, delete_blueprint_error_mapper
from ..errors.get_blueprint_error import GetBlueprintErrorBody, get_blueprint_error_mapper
from ..errors.list_blueprints_error import ListBlueprintsErrorBody, list_blueprints_error_mapper
from ..errors.update_blueprint_error import UpdateBlueprintErrorBody, update_blueprint_error_mapper
from ..models.blueprints_request import BlueprintsRequest, BlueprintsRequestDict
from ..models.blueprints_request_get_blueprint import BlueprintsRequestGetBlueprint, BlueprintsRequestGetBlueprintDict
from ..models.blueprints_request_list_blueprints import (
    BlueprintsRequestListBlueprints,
    BlueprintsRequestListBlueprintsDict,
)
from ..models.blueprints_request_update_blueprint import (
    BlueprintsRequestUpdateBlueprint,
    BlueprintsRequestUpdateBlueprintDict,
)
from ..models.create_blueprint_response import CreateBlueprintResponse
from ..models.get_blueprint_response import GetBlueprintResponse
from ..models.list_blueprints_response import ListBlueprintsResponse
from ..models.update_blueprint_response import UpdateBlueprintResponse
from ..server.server import Server


class Blueprints:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = BlueprintsWithRawResponse(client, server, auth)

    def create_blueprint(
        self,
        *,
        body: BlueprintsRequest | BlueprintsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateBlueprintResponse:
        """Creates an Amazon Bedrock Data Automation Blueprint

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
        return unwrap(self._with_raw_response.create_blueprint(body=body, request_options=request_options))

    def delete_blueprint(
        self,
        blueprint_arn: str,
        *,
        blueprint_version: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes an existing Amazon Bedrock Data Automation Blueprint

        Args:
            blueprint_arn: ARN generated at the server side when a Blueprint is created
            blueprint_version: Optional field to delete a specific Blueprint version
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockDataAutomationValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_blueprint(
                blueprint_arn, blueprint_version=blueprint_version, request_options=request_options
            ),
        )

    def get_blueprint(
        self,
        blueprint_arn: str,
        *,
        body: BlueprintsRequestGetBlueprint | BlueprintsRequestGetBlueprintDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetBlueprintResponse:
        """Gets an existing Amazon Bedrock Data Automation Blueprint

        Args:
            blueprint_arn: ARN generated at the server side when a Blueprint is created
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockDataAutomationValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_blueprint(blueprint_arn, body=body, request_options=request_options))

    def list_blueprints(
        self,
        *,
        body: BlueprintsRequestListBlueprints | BlueprintsRequestListBlueprintsDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListBlueprintsResponse:
        """Lists all existing Amazon Bedrock Data Automation Blueprints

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
        return unwrap(self._with_raw_response.list_blueprints(body=body, request_options=request_options))

    def update_blueprint(
        self,
        blueprint_arn: str,
        *,
        body: BlueprintsRequestUpdateBlueprint | BlueprintsRequestUpdateBlueprintDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateBlueprintResponse:
        """Updates an existing Amazon Bedrock Data Automation Blueprint

        Args:
            blueprint_arn: ARN generated at the server side when a Blueprint is created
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
            self._with_raw_response.update_blueprint(blueprint_arn, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> BlueprintsWithRawResponse:
        return self._with_raw_response


class AsyncBlueprints:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncBlueprintsWithRawResponse(client, server, auth)

    async def create_blueprint(
        self,
        *,
        body: BlueprintsRequest | BlueprintsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateBlueprintResponse:
        """Creates an Amazon Bedrock Data Automation Blueprint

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
        return unwrap(await self._with_raw_response.create_blueprint(body=body, request_options=request_options))

    async def delete_blueprint(
        self,
        blueprint_arn: str,
        *,
        blueprint_version: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes an existing Amazon Bedrock Data Automation Blueprint

        Args:
            blueprint_arn: ARN generated at the server side when a Blueprint is created
            blueprint_version: Optional field to delete a specific Blueprint version
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockDataAutomationValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_blueprint(
                blueprint_arn, blueprint_version=blueprint_version, request_options=request_options
            ),
        )

    async def get_blueprint(
        self,
        blueprint_arn: str,
        *,
        body: BlueprintsRequestGetBlueprint | BlueprintsRequestGetBlueprintDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetBlueprintResponse:
        """Gets an existing Amazon Bedrock Data Automation Blueprint

        Args:
            blueprint_arn: ARN generated at the server side when a Blueprint is created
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
            await self._with_raw_response.get_blueprint(blueprint_arn, body=body, request_options=request_options)
        )

    async def list_blueprints(
        self,
        *,
        body: BlueprintsRequestListBlueprints | BlueprintsRequestListBlueprintsDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListBlueprintsResponse:
        """Lists all existing Amazon Bedrock Data Automation Blueprints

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
        return unwrap(await self._with_raw_response.list_blueprints(body=body, request_options=request_options))

    async def update_blueprint(
        self,
        blueprint_arn: str,
        *,
        body: BlueprintsRequestUpdateBlueprint | BlueprintsRequestUpdateBlueprintDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateBlueprintResponse:
        """Updates an existing Amazon Bedrock Data Automation Blueprint

        Args:
            blueprint_arn: ARN generated at the server side when a Blueprint is created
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
            await self._with_raw_response.update_blueprint(blueprint_arn, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncBlueprintsWithRawResponse:
        return self._with_raw_response


class BlueprintsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_blueprint(
        self,
        *,
        body: BlueprintsRequest | BlueprintsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateBlueprintResponse, CreateBlueprintErrorBody]:
        """Creates an Amazon Bedrock Data Automation Blueprint

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_blueprints_api("/blueprints/"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BlueprintsRequest | BlueprintsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateBlueprintResponse],
            error_mapper=create_blueprint_error_mapper,
            request_options=request_options,
        )

    def delete_blueprint(
        self,
        blueprint_arn: str,
        *,
        blueprint_version: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteBlueprintErrorBody]:
        """Deletes an existing Amazon Bedrock Data Automation Blueprint

        Args:
            blueprint_arn: ARN generated at the server side when a Blueprint is created
            blueprint_version: Optional field to delete a specific Blueprint version
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_blueprints_api("/blueprints/{blueprintArn}/"),
            path_params=[param[str]("blueprintArn", blueprint_arn)],
            query_params=[param[str | None]("blueprintVersion", blueprint_version)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_blueprint_error_mapper,
            request_options=request_options,
        )

    def get_blueprint(
        self,
        blueprint_arn: str,
        *,
        body: BlueprintsRequestGetBlueprint | BlueprintsRequestGetBlueprintDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetBlueprintResponse, GetBlueprintErrorBody]:
        """Gets an existing Amazon Bedrock Data Automation Blueprint

        Args:
            blueprint_arn: ARN generated at the server side when a Blueprint is created
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_blueprints_api("/blueprints/{blueprintArn}/"),
            path_params=[param[str]("blueprintArn", blueprint_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BlueprintsRequestGetBlueprint | BlueprintsRequestGetBlueprintDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetBlueprintResponse],
            error_mapper=get_blueprint_error_mapper,
            request_options=request_options,
        )

    def list_blueprints(
        self,
        *,
        body: BlueprintsRequestListBlueprints | BlueprintsRequestListBlueprintsDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListBlueprintsResponse, ListBlueprintsErrorBody]:
        """Lists all existing Amazon Bedrock Data Automation Blueprints

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_blueprints_api("/blueprints/"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BlueprintsRequestListBlueprints | BlueprintsRequestListBlueprintsDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListBlueprintsResponse],
            error_mapper=list_blueprints_error_mapper,
            request_options=request_options,
        )

    def update_blueprint(
        self,
        blueprint_arn: str,
        *,
        body: BlueprintsRequestUpdateBlueprint | BlueprintsRequestUpdateBlueprintDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateBlueprintResponse, UpdateBlueprintErrorBody]:
        """Updates an existing Amazon Bedrock Data Automation Blueprint

        Args:
            blueprint_arn: ARN generated at the server side when a Blueprint is created
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_blueprints_api("/blueprints/{blueprintArn}/"),
            path_params=[param[str]("blueprintArn", blueprint_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BlueprintsRequestUpdateBlueprint | BlueprintsRequestUpdateBlueprintDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateBlueprintResponse],
            error_mapper=update_blueprint_error_mapper,
            request_options=request_options,
        )


class AsyncBlueprintsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_blueprint(
        self,
        *,
        body: BlueprintsRequest | BlueprintsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateBlueprintResponse, CreateBlueprintErrorBody]:
        """Creates an Amazon Bedrock Data Automation Blueprint

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_blueprints_api("/blueprints/"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BlueprintsRequest | BlueprintsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateBlueprintResponse],
            error_mapper=create_blueprint_error_mapper,
            request_options=request_options,
        )

    async def delete_blueprint(
        self,
        blueprint_arn: str,
        *,
        blueprint_version: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteBlueprintErrorBody]:
        """Deletes an existing Amazon Bedrock Data Automation Blueprint

        Args:
            blueprint_arn: ARN generated at the server side when a Blueprint is created
            blueprint_version: Optional field to delete a specific Blueprint version
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_blueprints_api("/blueprints/{blueprintArn}/"),
            path_params=[param[str]("blueprintArn", blueprint_arn)],
            query_params=[param[str | None]("blueprintVersion", blueprint_version)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_blueprint_error_mapper,
            request_options=request_options,
        )

    async def get_blueprint(
        self,
        blueprint_arn: str,
        *,
        body: BlueprintsRequestGetBlueprint | BlueprintsRequestGetBlueprintDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetBlueprintResponse, GetBlueprintErrorBody]:
        """Gets an existing Amazon Bedrock Data Automation Blueprint

        Args:
            blueprint_arn: ARN generated at the server side when a Blueprint is created
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_blueprints_api("/blueprints/{blueprintArn}/"),
            path_params=[param[str]("blueprintArn", blueprint_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BlueprintsRequestGetBlueprint | BlueprintsRequestGetBlueprintDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetBlueprintResponse],
            error_mapper=get_blueprint_error_mapper,
            request_options=request_options,
        )

    async def list_blueprints(
        self,
        *,
        body: BlueprintsRequestListBlueprints | BlueprintsRequestListBlueprintsDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListBlueprintsResponse, ListBlueprintsErrorBody]:
        """Lists all existing Amazon Bedrock Data Automation Blueprints

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_blueprints_api("/blueprints/"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BlueprintsRequestListBlueprints | BlueprintsRequestListBlueprintsDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListBlueprintsResponse],
            error_mapper=list_blueprints_error_mapper,
            request_options=request_options,
        )

    async def update_blueprint(
        self,
        blueprint_arn: str,
        *,
        body: BlueprintsRequestUpdateBlueprint | BlueprintsRequestUpdateBlueprintDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateBlueprintResponse, UpdateBlueprintErrorBody]:
        """Updates an existing Amazon Bedrock Data Automation Blueprint

        Args:
            blueprint_arn: ARN generated at the server side when a Blueprint is created
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_blueprints_api("/blueprints/{blueprintArn}/"),
            path_params=[param[str]("blueprintArn", blueprint_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BlueprintsRequestUpdateBlueprint | BlueprintsRequestUpdateBlueprintDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateBlueprintResponse],
            error_mapper=update_blueprint_error_mapper,
            request_options=request_options,
        )
