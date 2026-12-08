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
from ..errors.create_browser_error import CreateBrowserErrorBody, create_browser_error_mapper
from ..errors.delete_browser_error import DeleteBrowserErrorBody, delete_browser_error_mapper
from ..errors.get_browser_error import GetBrowserErrorBody, get_browser_error_mapper
from ..errors.list_browsers_error import ListBrowsersErrorBody, list_browsers_error_mapper
from ..models.browsers_request import BrowsersRequest, BrowsersRequestDict
from ..models.create_browser_response import CreateBrowserResponse
from ..models.delete_browser_response import DeleteBrowserResponse
from ..models.enums.type_list_browsers import TypeListBrowsersOrStr
from ..models.get_browser_response import GetBrowserResponse
from ..models.list_browsers_response import ListBrowsersResponse
from ..server.server import Server


class Browsers:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = BrowsersWithRawResponse(client, server, auth)

    def create_browser(
        self,
        *,
        body: BrowsersRequest | BrowsersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateBrowserResponse:
        """Creates a custom browser.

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
        return unwrap(self._with_raw_response.create_browser(body=body, request_options=request_options))

    def delete_browser(
        self, browser_id: str, *, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteBrowserResponse:
        """Deletes a custom browser.

        Args:
            browser_id: The unique identifier of the browser to delete.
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
            self._with_raw_response.delete_browser(
                browser_id, client_token=client_token, request_options=request_options
            ),
        )

    def get_browser(
        self, browser_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetBrowserResponse:
        """Gets information about a custom browser.

        Args:
            browser_id: The unique identifier of the browser to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ``error`` is ``ServiceQuotaExceededException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.get_browser(browser_id, request_options=request_options))

    def list_browsers(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        type_: TypeListBrowsersOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListBrowsersResponse:
        """Lists all custom browsers in your account.

        Args:
            max_results: The maximum number of results to return in a single call. The default value is 10. The maximum
                value is 50.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            type_: The type of browsers to list. If not specified, all browser types are returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | AccessDeniedException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_browsers(
                max_results=max_results, next_token=next_token, type_=type_, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> BrowsersWithRawResponse:
        return self._with_raw_response


class AsyncBrowsers:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncBrowsersWithRawResponse(client, server, auth)

    async def create_browser(
        self,
        *,
        body: BrowsersRequest | BrowsersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateBrowserResponse:
        """Creates a custom browser.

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
        return unwrap(await self._with_raw_response.create_browser(body=body, request_options=request_options))

    async def delete_browser(
        self,
        browser_id: str,
        *,
        client_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteBrowserResponse:
        """Deletes a custom browser.

        Args:
            browser_id: The unique identifier of the browser to delete.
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
            await self._with_raw_response.delete_browser(
                browser_id, client_token=client_token, request_options=request_options
            ),
        )

    async def get_browser(
        self, browser_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetBrowserResponse:
        """Gets information about a custom browser.

        Args:
            browser_id: The unique identifier of the browser to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ``error`` is ``ServiceQuotaExceededException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.get_browser(browser_id, request_options=request_options))

    async def list_browsers(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        type_: TypeListBrowsersOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListBrowsersResponse:
        """Lists all custom browsers in your account.

        Args:
            max_results: The maximum number of results to return in a single call. The default value is 10. The maximum
                value is 50.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            type_: The type of browsers to list. If not specified, all browser types are returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | AccessDeniedException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_browsers(
                max_results=max_results, next_token=next_token, type_=type_, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncBrowsersWithRawResponse:
        return self._with_raw_response


class BrowsersWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_browser(
        self,
        *,
        body: BrowsersRequest | BrowsersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateBrowserResponse, CreateBrowserErrorBody]:
        """Creates a custom browser.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/browsers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BrowsersRequest | BrowsersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateBrowserResponse],
            error_mapper=create_browser_error_mapper,
            request_options=request_options,
        )

    def delete_browser(
        self, browser_id: str, *, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteBrowserResponse, DeleteBrowserErrorBody]:
        """Deletes a custom browser.

        Args:
            browser_id: The unique identifier of the browser to delete.
            client_token: A unique, case-sensitive identifier to ensure idempotency of the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/browsers/{browserId}"),
            path_params=[param[str]("browserId", browser_id)],
            query_params=[param[str | None]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteBrowserResponse],
            error_mapper=delete_browser_error_mapper,
            request_options=request_options,
        )

    def get_browser(
        self, browser_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetBrowserResponse, GetBrowserErrorBody]:
        """Gets information about a custom browser.

        Args:
            browser_id: The unique identifier of the browser to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/browsers/{browserId}"),
            path_params=[param[str]("browserId", browser_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetBrowserResponse],
            error_mapper=get_browser_error_mapper,
            request_options=request_options,
        )

    def list_browsers(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        type_: TypeListBrowsersOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListBrowsersResponse, ListBrowsersErrorBody]:
        """Lists all custom browsers in your account.

        Args:
            max_results: The maximum number of results to return in a single call. The default value is 10. The maximum
                value is 50.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            type_: The type of browsers to list. If not specified, all browser types are returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/browsers"),
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[TypeListBrowsersOrStr | None]("type", type_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListBrowsersResponse],
            error_mapper=list_browsers_error_mapper,
            request_options=request_options,
        )


class AsyncBrowsersWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_browser(
        self,
        *,
        body: BrowsersRequest | BrowsersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateBrowserResponse, CreateBrowserErrorBody]:
        """Creates a custom browser.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/browsers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BrowsersRequest | BrowsersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateBrowserResponse],
            error_mapper=create_browser_error_mapper,
            request_options=request_options,
        )

    async def delete_browser(
        self,
        browser_id: str,
        *,
        client_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteBrowserResponse, DeleteBrowserErrorBody]:
        """Deletes a custom browser.

        Args:
            browser_id: The unique identifier of the browser to delete.
            client_token: A unique, case-sensitive identifier to ensure idempotency of the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/browsers/{browserId}"),
            path_params=[param[str]("browserId", browser_id)],
            query_params=[param[str | None]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteBrowserResponse],
            error_mapper=delete_browser_error_mapper,
            request_options=request_options,
        )

    async def get_browser(
        self, browser_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetBrowserResponse, GetBrowserErrorBody]:
        """Gets information about a custom browser.

        Args:
            browser_id: The unique identifier of the browser to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/browsers/{browserId}"),
            path_params=[param[str]("browserId", browser_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetBrowserResponse],
            error_mapper=get_browser_error_mapper,
            request_options=request_options,
        )

    async def list_browsers(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        type_: TypeListBrowsersOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListBrowsersResponse, ListBrowsersErrorBody]:
        """Lists all custom browsers in your account.

        Args:
            max_results: The maximum number of results to return in a single call. The default value is 10. The maximum
                value is 50.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            type_: The type of browsers to list. If not specified, all browser types are returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/browsers"),
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[TypeListBrowsersOrStr | None]("type", type_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListBrowsersResponse],
            error_mapper=list_browsers_error_mapper,
            request_options=request_options,
        )
