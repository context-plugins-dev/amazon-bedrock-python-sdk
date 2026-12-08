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
from ..errors.create_code_interpreter_error import CreateCodeInterpreterErrorBody, create_code_interpreter_error_mapper
from ..errors.delete_code_interpreter_error import DeleteCodeInterpreterErrorBody, delete_code_interpreter_error_mapper
from ..errors.get_code_interpreter_error import GetCodeInterpreterErrorBody, get_code_interpreter_error_mapper
from ..errors.list_code_interpreters_error import ListCodeInterpretersErrorBody, list_code_interpreters_error_mapper
from ..models.code_interpreters_request import CodeInterpretersRequest, CodeInterpretersRequestDict
from ..models.create_code_interpreter_response import CreateCodeInterpreterResponse
from ..models.delete_code_interpreter_response import DeleteCodeInterpreterResponse
from ..models.enums.type_list_browsers import TypeListBrowsersOrStr
from ..models.get_code_interpreter_response import GetCodeInterpreterResponse
from ..models.list_code_interpreters_response import ListCodeInterpretersResponse
from ..server.server import Server


class CodeInterpreters:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CodeInterpretersWithRawResponse(client, server, auth)

    def create_code_interpreter(
        self,
        *,
        body: CodeInterpretersRequest | CodeInterpretersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateCodeInterpreterResponse:
        """Creates a custom code interpreter.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``BedrockAgentcoreControlValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_code_interpreter(body=body, request_options=request_options))

    def delete_code_interpreter(
        self,
        code_interpreter_id: str,
        *,
        client_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeleteCodeInterpreterResponse:
        """Deletes a custom code interpreter.

        Args:
            code_interpreter_id: The unique identifier of the code interpreter to delete.
            client_token: A unique, case-sensitive identifier to ensure idempotency of the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_code_interpreter(
                code_interpreter_id, client_token=client_token, request_options=request_options
            ),
        )

    def get_code_interpreter(
        self, code_interpreter_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetCodeInterpreterResponse:
        """Gets information about a custom code interpreter.

        Args:
            code_interpreter_id: The unique identifier of the code interpreter to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ``error`` is ``ServiceQuotaExceededException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_code_interpreter(code_interpreter_id, request_options=request_options)
        )

    def list_code_interpreters(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        type_: TypeListBrowsersOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListCodeInterpretersResponse:
        """Lists all custom code interpreters in your account.

        Args:
            max_results: The maximum number of results to return in the response.
            next_token: A token to retrieve the next page of results.
            type_: The type of code interpreters to list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | AccessDeniedException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_code_interpreters(
                max_results=max_results, next_token=next_token, type_=type_, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> CodeInterpretersWithRawResponse:
        return self._with_raw_response


class AsyncCodeInterpreters:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCodeInterpretersWithRawResponse(client, server, auth)

    async def create_code_interpreter(
        self,
        *,
        body: CodeInterpretersRequest | CodeInterpretersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateCodeInterpreterResponse:
        """Creates a custom code interpreter.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``BedrockAgentcoreControlValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.create_code_interpreter(body=body, request_options=request_options))

    async def delete_code_interpreter(
        self,
        code_interpreter_id: str,
        *,
        client_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteCodeInterpreterResponse:
        """Deletes a custom code interpreter.

        Args:
            code_interpreter_id: The unique identifier of the code interpreter to delete.
            client_token: A unique, case-sensitive identifier to ensure idempotency of the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_code_interpreter(
                code_interpreter_id, client_token=client_token, request_options=request_options
            ),
        )

    async def get_code_interpreter(
        self, code_interpreter_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetCodeInterpreterResponse:
        """Gets information about a custom code interpreter.

        Args:
            code_interpreter_id: The unique identifier of the code interpreter to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ``error`` is ``ServiceQuotaExceededException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_code_interpreter(code_interpreter_id, request_options=request_options)
        )

    async def list_code_interpreters(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        type_: TypeListBrowsersOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListCodeInterpretersResponse:
        """Lists all custom code interpreters in your account.

        Args:
            max_results: The maximum number of results to return in the response.
            next_token: A token to retrieve the next page of results.
            type_: The type of code interpreters to list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | AccessDeniedException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_code_interpreters(
                max_results=max_results, next_token=next_token, type_=type_, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncCodeInterpretersWithRawResponse:
        return self._with_raw_response


class CodeInterpretersWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_code_interpreter(
        self,
        *,
        body: CodeInterpretersRequest | CodeInterpretersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateCodeInterpreterResponse, CreateCodeInterpreterErrorBody]:
        """Creates a custom code interpreter.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/code-interpreters"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CodeInterpretersRequest | CodeInterpretersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateCodeInterpreterResponse],
            error_mapper=create_code_interpreter_error_mapper,
            request_options=request_options,
        )

    def delete_code_interpreter(
        self,
        code_interpreter_id: str,
        *,
        client_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteCodeInterpreterResponse, DeleteCodeInterpreterErrorBody]:
        """Deletes a custom code interpreter.

        Args:
            code_interpreter_id: The unique identifier of the code interpreter to delete.
            client_token: A unique, case-sensitive identifier to ensure idempotency of the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/code-interpreters/{codeInterpreterId}"
            ),
            path_params=[param[str]("codeInterpreterId", code_interpreter_id)],
            query_params=[param[str | None]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteCodeInterpreterResponse],
            error_mapper=delete_code_interpreter_error_mapper,
            request_options=request_options,
        )

    def get_code_interpreter(
        self, code_interpreter_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetCodeInterpreterResponse, GetCodeInterpreterErrorBody]:
        """Gets information about a custom code interpreter.

        Args:
            code_interpreter_id: The unique identifier of the code interpreter to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/code-interpreters/{codeInterpreterId}"
            ),
            path_params=[param[str]("codeInterpreterId", code_interpreter_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetCodeInterpreterResponse],
            error_mapper=get_code_interpreter_error_mapper,
            request_options=request_options,
        )

    def list_code_interpreters(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        type_: TypeListBrowsersOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCodeInterpretersResponse, ListCodeInterpretersErrorBody]:
        """Lists all custom code interpreters in your account.

        Args:
            max_results: The maximum number of results to return in the response.
            next_token: A token to retrieve the next page of results.
            type_: The type of code interpreters to list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/code-interpreters"),
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[TypeListBrowsersOrStr | None]("type", type_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListCodeInterpretersResponse],
            error_mapper=list_code_interpreters_error_mapper,
            request_options=request_options,
        )


class AsyncCodeInterpretersWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_code_interpreter(
        self,
        *,
        body: CodeInterpretersRequest | CodeInterpretersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateCodeInterpreterResponse, CreateCodeInterpreterErrorBody]:
        """Creates a custom code interpreter.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/code-interpreters"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CodeInterpretersRequest | CodeInterpretersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateCodeInterpreterResponse],
            error_mapper=create_code_interpreter_error_mapper,
            request_options=request_options,
        )

    async def delete_code_interpreter(
        self,
        code_interpreter_id: str,
        *,
        client_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteCodeInterpreterResponse, DeleteCodeInterpreterErrorBody]:
        """Deletes a custom code interpreter.

        Args:
            code_interpreter_id: The unique identifier of the code interpreter to delete.
            client_token: A unique, case-sensitive identifier to ensure idempotency of the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/code-interpreters/{codeInterpreterId}"
            ),
            path_params=[param[str]("codeInterpreterId", code_interpreter_id)],
            query_params=[param[str | None]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteCodeInterpreterResponse],
            error_mapper=delete_code_interpreter_error_mapper,
            request_options=request_options,
        )

    async def get_code_interpreter(
        self, code_interpreter_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetCodeInterpreterResponse, GetCodeInterpreterErrorBody]:
        """Gets information about a custom code interpreter.

        Args:
            code_interpreter_id: The unique identifier of the code interpreter to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/code-interpreters/{codeInterpreterId}"
            ),
            path_params=[param[str]("codeInterpreterId", code_interpreter_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetCodeInterpreterResponse],
            error_mapper=get_code_interpreter_error_mapper,
            request_options=request_options,
        )

    async def list_code_interpreters(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        type_: TypeListBrowsersOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCodeInterpretersResponse, ListCodeInterpretersErrorBody]:
        """Lists all custom code interpreters in your account.

        Args:
            max_results: The maximum number of results to return in the response.
            next_token: A token to retrieve the next page of results.
            type_: The type of code interpreters to list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/code-interpreters"),
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[TypeListBrowsersOrStr | None]("type", type_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListCodeInterpretersResponse],
            error_mapper=list_code_interpreters_error_mapper,
            request_options=request_options,
        )
