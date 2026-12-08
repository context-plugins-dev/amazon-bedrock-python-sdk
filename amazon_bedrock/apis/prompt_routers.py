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
from ..errors.create_prompt_router_error import CreatePromptRouterErrorBody, create_prompt_router_error_mapper
from ..errors.delete_prompt_router_error import DeletePromptRouterErrorBody, delete_prompt_router_error_mapper
from ..errors.get_prompt_router_error import GetPromptRouterErrorBody, get_prompt_router_error_mapper
from ..errors.list_prompt_routers_error import ListPromptRoutersErrorBody, list_prompt_routers_error_mapper
from ..models.create_prompt_router_response import CreatePromptRouterResponse
from ..models.enums.type_list_prompt_routers import TypeListPromptRoutersOrStr
from ..models.get_prompt_router_response import GetPromptRouterResponse
from ..models.list_prompt_routers_response import ListPromptRoutersResponse
from ..models.prompt_routers_request import PromptRoutersRequest, PromptRoutersRequestDict
from ..server.server import Server


class PromptRouters:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PromptRoutersWithRawResponse(client, server, auth)

    def create_prompt_router(
        self,
        *,
        body: PromptRoutersRequest | PromptRoutersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreatePromptRouterResponse:
        """Creates a prompt router that manages the routing of requests between multiple foundation models based on the
        routing criteria.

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
        return unwrap(self._with_raw_response.create_prompt_router(body=body, request_options=request_options))

    def delete_prompt_router(
        self, prompt_router_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a specified prompt router. This action cannot be undone.

        Args:
            prompt_router_arn: The Amazon Resource Name (ARN) of the prompt router to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_prompt_router(prompt_router_arn, request_options=request_options))

    def get_prompt_router(
        self, prompt_router_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetPromptRouterResponse:
        """Retrieves details about a prompt router.

        Args:
            prompt_router_arn: The prompt router's ARN
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_prompt_router(prompt_router_arn, request_options=request_options))

    def list_prompt_routers(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        type_: TypeListPromptRoutersOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListPromptRoutersResponse:
        """Retrieves a list of prompt routers.

        Args:
            max_results: The maximum number of prompt routers to return in one page of results.
            next_token: Specify the pagination token from a previous request to retrieve the next page of results.
            type_: The type of the prompt routers, such as whether it's default or custom.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_prompt_routers(
                max_results=max_results, next_token=next_token, type_=type_, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> PromptRoutersWithRawResponse:
        return self._with_raw_response


class AsyncPromptRouters:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPromptRoutersWithRawResponse(client, server, auth)

    async def create_prompt_router(
        self,
        *,
        body: PromptRoutersRequest | PromptRoutersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreatePromptRouterResponse:
        """Creates a prompt router that manages the routing of requests between multiple foundation models based on the
        routing criteria.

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
        return unwrap(await self._with_raw_response.create_prompt_router(body=body, request_options=request_options))

    async def delete_prompt_router(
        self, prompt_router_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a specified prompt router. This action cannot be undone.

        Args:
            prompt_router_arn: The Amazon Resource Name (ARN) of the prompt router to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_prompt_router(prompt_router_arn, request_options=request_options)
        )

    async def get_prompt_router(
        self, prompt_router_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetPromptRouterResponse:
        """Retrieves details about a prompt router.

        Args:
            prompt_router_arn: The prompt router's ARN
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_prompt_router(prompt_router_arn, request_options=request_options)
        )

    async def list_prompt_routers(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        type_: TypeListPromptRoutersOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListPromptRoutersResponse:
        """Retrieves a list of prompt routers.

        Args:
            max_results: The maximum number of prompt routers to return in one page of results.
            next_token: Specify the pagination token from a previous request to retrieve the next page of results.
            type_: The type of the prompt routers, such as whether it's default or custom.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_prompt_routers(
                max_results=max_results, next_token=next_token, type_=type_, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncPromptRoutersWithRawResponse:
        return self._with_raw_response


class PromptRoutersWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_prompt_router(
        self,
        *,
        body: PromptRoutersRequest | PromptRoutersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePromptRouterResponse, CreatePromptRouterErrorBody]:
        """Creates a prompt router that manages the routing of requests between multiple foundation models based on the
        routing criteria.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api("/prompt-routers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PromptRoutersRequest | PromptRoutersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreatePromptRouterResponse],
            error_mapper=create_prompt_router_error_mapper,
            request_options=request_options,
        )

    def delete_prompt_router(
        self, prompt_router_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeletePromptRouterErrorBody]:
        """Deletes a specified prompt router. This action cannot be undone.

        Args:
            prompt_router_arn: The Amazon Resource Name (ARN) of the prompt router to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/prompt-routers/{promptRouterArn}"
            ),
            path_params=[param[str]("promptRouterArn", prompt_router_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_prompt_router_error_mapper,
            request_options=request_options,
        )

    def get_prompt_router(
        self, prompt_router_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetPromptRouterResponse, GetPromptRouterErrorBody]:
        """Retrieves details about a prompt router.

        Args:
            prompt_router_arn: The prompt router's ARN
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/prompt-routers/{promptRouterArn}"
            ),
            path_params=[param[str]("promptRouterArn", prompt_router_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetPromptRouterResponse],
            error_mapper=get_prompt_router_error_mapper,
            request_options=request_options,
        )

    def list_prompt_routers(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        type_: TypeListPromptRoutersOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPromptRoutersResponse, ListPromptRoutersErrorBody]:
        """Retrieves a list of prompt routers.

        Args:
            max_results: The maximum number of prompt routers to return in one page of results.
            next_token: Specify the pagination token from a previous request to retrieve the next page of results.
            type_: The type of the prompt routers, such as whether it's default or custom.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api("/prompt-routers"),
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[TypeListPromptRoutersOrStr | None]("type", type_),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListPromptRoutersResponse],
            error_mapper=list_prompt_routers_error_mapper,
            request_options=request_options,
        )


class AsyncPromptRoutersWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_prompt_router(
        self,
        *,
        body: PromptRoutersRequest | PromptRoutersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePromptRouterResponse, CreatePromptRouterErrorBody]:
        """Creates a prompt router that manages the routing of requests between multiple foundation models based on the
        routing criteria.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api("/prompt-routers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PromptRoutersRequest | PromptRoutersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreatePromptRouterResponse],
            error_mapper=create_prompt_router_error_mapper,
            request_options=request_options,
        )

    async def delete_prompt_router(
        self, prompt_router_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeletePromptRouterErrorBody]:
        """Deletes a specified prompt router. This action cannot be undone.

        Args:
            prompt_router_arn: The Amazon Resource Name (ARN) of the prompt router to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/prompt-routers/{promptRouterArn}"
            ),
            path_params=[param[str]("promptRouterArn", prompt_router_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_prompt_router_error_mapper,
            request_options=request_options,
        )

    async def get_prompt_router(
        self, prompt_router_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetPromptRouterResponse, GetPromptRouterErrorBody]:
        """Retrieves details about a prompt router.

        Args:
            prompt_router_arn: The prompt router's ARN
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/prompt-routers/{promptRouterArn}"
            ),
            path_params=[param[str]("promptRouterArn", prompt_router_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetPromptRouterResponse],
            error_mapper=get_prompt_router_error_mapper,
            request_options=request_options,
        )

    async def list_prompt_routers(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        type_: TypeListPromptRoutersOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPromptRoutersResponse, ListPromptRoutersErrorBody]:
        """Retrieves a list of prompt routers.

        Args:
            max_results: The maximum number of prompt routers to return in one page of results.
            next_token: Specify the pagination token from a previous request to retrieve the next page of results.
            type_: The type of the prompt routers, such as whether it's default or custom.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api("/prompt-routers"),
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[TypeListPromptRoutersOrStr | None]("type", type_),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListPromptRoutersResponse],
            error_mapper=list_prompt_routers_error_mapper,
            request_options=request_options,
        )
