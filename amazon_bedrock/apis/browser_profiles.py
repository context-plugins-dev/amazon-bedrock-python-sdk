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
from ..errors.create_browser_profile_error import CreateBrowserProfileErrorBody, create_browser_profile_error_mapper
from ..errors.delete_browser_profile_error import DeleteBrowserProfileErrorBody, delete_browser_profile_error_mapper
from ..errors.get_browser_profile_error import GetBrowserProfileErrorBody, get_browser_profile_error_mapper
from ..errors.list_browser_profiles_error import ListBrowserProfilesErrorBody, list_browser_profiles_error_mapper
from ..models.browser_profiles_request import BrowserProfilesRequest, BrowserProfilesRequestDict
from ..models.browser_profiles_request_list_browser_profiles import (
    BrowserProfilesRequestListBrowserProfiles,
    BrowserProfilesRequestListBrowserProfilesDict,
)
from ..models.create_browser_profile_response import CreateBrowserProfileResponse
from ..models.delete_browser_profile_response import DeleteBrowserProfileResponse
from ..models.get_browser_profile_response import GetBrowserProfileResponse
from ..models.list_browser_profiles_response import ListBrowserProfilesResponse
from ..server.server import Server


class BrowserProfiles:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = BrowserProfilesWithRawResponse(client, server, auth)

    def create_browser_profile(
        self,
        *,
        body: BrowserProfilesRequest | BrowserProfilesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateBrowserProfileResponse:
        """Creates a browser profile in Amazon Bedrock AgentCore. A browser profile stores persistent browser data such
        as cookies, local storage, session storage, and browsing history that can be saved from browser sessions and
        reused in subsequent sessions.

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
        return unwrap(self._with_raw_response.create_browser_profile(body=body, request_options=request_options))

    def delete_browser_profile(
        self, profile_id: str, *, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteBrowserProfileResponse:
        """Deletes a browser profile.

        Args:
            profile_id: The unique identifier of the browser profile to delete.
            client_token: A unique, case-sensitive identifier to ensure idempotency of the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``BedrockAgentcoreControlValidationException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_browser_profile(
                profile_id, client_token=client_token, request_options=request_options
            ),
        )

    def get_browser_profile(
        self, profile_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetBrowserProfileResponse:
        """Gets information about a browser profile.

        Args:
            profile_id: The unique identifier of the browser profile to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_browser_profile(profile_id, request_options=request_options))

    def list_browser_profiles(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: BrowserProfilesRequestListBrowserProfiles | BrowserProfilesRequestListBrowserProfilesDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListBrowserProfilesResponse:
        """Lists all browser profiles in your account.

        Args:
            max_results: The maximum number of results to return in the response.
            next_token: A token to retrieve the next page of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | AccessDeniedException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_browser_profiles(
                max_results=max_results, next_token=next_token, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> BrowserProfilesWithRawResponse:
        return self._with_raw_response


class AsyncBrowserProfiles:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncBrowserProfilesWithRawResponse(client, server, auth)

    async def create_browser_profile(
        self,
        *,
        body: BrowserProfilesRequest | BrowserProfilesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateBrowserProfileResponse:
        """Creates a browser profile in Amazon Bedrock AgentCore. A browser profile stores persistent browser data such
        as cookies, local storage, session storage, and browsing history that can be saved from browser sessions and
        reused in subsequent sessions.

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
        return unwrap(await self._with_raw_response.create_browser_profile(body=body, request_options=request_options))

    async def delete_browser_profile(
        self,
        profile_id: str,
        *,
        client_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteBrowserProfileResponse:
        """Deletes a browser profile.

        Args:
            profile_id: The unique identifier of the browser profile to delete.
            client_token: A unique, case-sensitive identifier to ensure idempotency of the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``BedrockAgentcoreControlValidationException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_browser_profile(
                profile_id, client_token=client_token, request_options=request_options
            ),
        )

    async def get_browser_profile(
        self, profile_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetBrowserProfileResponse:
        """Gets information about a browser profile.

        Args:
            profile_id: The unique identifier of the browser profile to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_browser_profile(profile_id, request_options=request_options))

    async def list_browser_profiles(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: BrowserProfilesRequestListBrowserProfiles | BrowserProfilesRequestListBrowserProfilesDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListBrowserProfilesResponse:
        """Lists all browser profiles in your account.

        Args:
            max_results: The maximum number of results to return in the response.
            next_token: A token to retrieve the next page of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | AccessDeniedException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_browser_profiles(
                max_results=max_results, next_token=next_token, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncBrowserProfilesWithRawResponse:
        return self._with_raw_response


class BrowserProfilesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_browser_profile(
        self,
        *,
        body: BrowserProfilesRequest | BrowserProfilesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateBrowserProfileResponse, CreateBrowserProfileErrorBody]:
        """Creates a browser profile in Amazon Bedrock AgentCore. A browser profile stores persistent browser data such
        as cookies, local storage, session storage, and browsing history that can be saved from browser sessions and
        reused in subsequent sessions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/browser-profiles"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BrowserProfilesRequest | BrowserProfilesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateBrowserProfileResponse],
            error_mapper=create_browser_profile_error_mapper,
            request_options=request_options,
        )

    def delete_browser_profile(
        self, profile_id: str, *, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteBrowserProfileResponse, DeleteBrowserProfileErrorBody]:
        """Deletes a browser profile.

        Args:
            profile_id: The unique identifier of the browser profile to delete.
            client_token: A unique, case-sensitive identifier to ensure idempotency of the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/browser-profiles/{profileId}"),
            path_params=[param[str]("profileId", profile_id)],
            query_params=[param[str | None]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteBrowserProfileResponse],
            error_mapper=delete_browser_profile_error_mapper,
            request_options=request_options,
        )

    def get_browser_profile(
        self, profile_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetBrowserProfileResponse, GetBrowserProfileErrorBody]:
        """Gets information about a browser profile.

        Args:
            profile_id: The unique identifier of the browser profile to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/browser-profiles/{profileId}"),
            path_params=[param[str]("profileId", profile_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetBrowserProfileResponse],
            error_mapper=get_browser_profile_error_mapper,
            request_options=request_options,
        )

    def list_browser_profiles(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: BrowserProfilesRequestListBrowserProfiles | BrowserProfilesRequestListBrowserProfilesDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListBrowserProfilesResponse, ListBrowserProfilesErrorBody]:
        """Lists all browser profiles in your account.

        Args:
            max_results: The maximum number of results to return in the response.
            next_token: A token to retrieve the next page of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/browser-profiles"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                BrowserProfilesRequestListBrowserProfiles | BrowserProfilesRequestListBrowserProfilesDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListBrowserProfilesResponse],
            error_mapper=list_browser_profiles_error_mapper,
            request_options=request_options,
        )


class AsyncBrowserProfilesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_browser_profile(
        self,
        *,
        body: BrowserProfilesRequest | BrowserProfilesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateBrowserProfileResponse, CreateBrowserProfileErrorBody]:
        """Creates a browser profile in Amazon Bedrock AgentCore. A browser profile stores persistent browser data such
        as cookies, local storage, session storage, and browsing history that can be saved from browser sessions and
        reused in subsequent sessions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/browser-profiles"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BrowserProfilesRequest | BrowserProfilesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateBrowserProfileResponse],
            error_mapper=create_browser_profile_error_mapper,
            request_options=request_options,
        )

    async def delete_browser_profile(
        self,
        profile_id: str,
        *,
        client_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteBrowserProfileResponse, DeleteBrowserProfileErrorBody]:
        """Deletes a browser profile.

        Args:
            profile_id: The unique identifier of the browser profile to delete.
            client_token: A unique, case-sensitive identifier to ensure idempotency of the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/browser-profiles/{profileId}"),
            path_params=[param[str]("profileId", profile_id)],
            query_params=[param[str | None]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteBrowserProfileResponse],
            error_mapper=delete_browser_profile_error_mapper,
            request_options=request_options,
        )

    async def get_browser_profile(
        self, profile_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetBrowserProfileResponse, GetBrowserProfileErrorBody]:
        """Gets information about a browser profile.

        Args:
            profile_id: The unique identifier of the browser profile to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/browser-profiles/{profileId}"),
            path_params=[param[str]("profileId", profile_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetBrowserProfileResponse],
            error_mapper=get_browser_profile_error_mapper,
            request_options=request_options,
        )

    async def list_browser_profiles(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: BrowserProfilesRequestListBrowserProfiles | BrowserProfilesRequestListBrowserProfilesDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListBrowserProfilesResponse, ListBrowserProfilesErrorBody]:
        """Lists all browser profiles in your account.

        Args:
            max_results: The maximum number of results to return in the response.
            next_token: A token to retrieve the next page of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/browser-profiles"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                BrowserProfilesRequestListBrowserProfiles | BrowserProfilesRequestListBrowserProfilesDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListBrowserProfilesResponse],
            error_mapper=list_browser_profiles_error_mapper,
            request_options=request_options,
        )
