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
from ..errors.get_async_invoke_error import GetAsyncInvokeErrorBody, get_async_invoke_error_mapper
from ..errors.list_async_invokes_error import ListAsyncInvokesErrorBody, list_async_invokes_error_mapper
from ..errors.start_async_invoke_error import StartAsyncInvokeErrorBody, start_async_invoke_error_mapper
from ..models.async_invoke_request import AsyncInvokeRequest, AsyncInvokeRequestDict
from ..models.enums.sort_by_amazon_bedrock_async_invoke_api import SortByAmazonBedrockAsyncInvokeApiOrStr
from ..models.enums.sort_order import SortOrderOrStr
from ..models.enums.status_equals import StatusEqualsOrStr
from ..models.get_async_invoke_response import GetAsyncInvokeResponse
from ..models.list_async_invokes_response import ListAsyncInvokesResponse
from ..models.start_async_invoke_response import StartAsyncInvokeResponse
from ..server.server import Server


class AsyncInvoke:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AsyncInvokeWithRawResponse(client, server, auth)

    def get_async_invoke(
        self, invocation_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetAsyncInvokeResponse:
        """Retrieve information about an asynchronous invocation.

        Args:
            invocation_arn: The invocation's ARN.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.get_async_invoke(invocation_arn, request_options=request_options))

    def list_async_invokes(
        self,
        *,
        submit_time_after: RFC3339DateTime | None = None,
        submit_time_before: RFC3339DateTime | None = None,
        status_equals: StatusEqualsOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        sort_by: SortByAmazonBedrockAsyncInvokeApiOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAsyncInvokesResponse:
        """Lists asynchronous invocations.

        Args:
            submit_time_after: Include invocations submitted after this time.
            submit_time_before: Include invocations submitted before this time.
            status_equals: Filter invocations by status.
            max_results: The maximum number of invocations to return in one page of results.
            next_token: Specify the pagination token from a previous request to retrieve the next page of results.
            sort_by: How to sort the response.
            sort_order: The sorting order for the response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_async_invokes(
                submit_time_after=submit_time_after,
                submit_time_before=submit_time_before,
                status_equals=status_equals,
                max_results=max_results,
                next_token=next_token,
                sort_by=sort_by,
                sort_order=sort_order,
                request_options=request_options,
            ),
        )

    def start_async_invoke(
        self,
        *,
        body: AsyncInvokeRequest | AsyncInvokeRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartAsyncInvokeResponse:
        """Starts an asynchronous invocation. This operation requires permission for the bedrock:InvokeModel action. To
        deny all inference access to resources that you specify in the modelId field, you need to deny access to the
        bedrock:InvokeModel and bedrock:InvokeModelWithResponseStream actions. Doing this also denies access to the
        resource through the Converse API actions (Converse and ConverseStream). For more information see Deny access
        for inference on specific models.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ServiceQuotaExceededException; ValidationException
                InternalServerException ResourceNotFoundException ServiceUnavailableException ThrottlingException
                ``error`` is ``ConflictException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.start_async_invoke(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncInvokeWithRawResponse:
        return self._with_raw_response


class AsyncAsyncInvoke:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAsyncInvokeWithRawResponse(client, server, auth)

    async def get_async_invoke(
        self, invocation_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetAsyncInvokeResponse:
        """Retrieve information about an asynchronous invocation.

        Args:
            invocation_arn: The invocation's ARN.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.get_async_invoke(invocation_arn, request_options=request_options))

    async def list_async_invokes(
        self,
        *,
        submit_time_after: RFC3339DateTime | None = None,
        submit_time_before: RFC3339DateTime | None = None,
        status_equals: StatusEqualsOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        sort_by: SortByAmazonBedrockAsyncInvokeApiOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAsyncInvokesResponse:
        """Lists asynchronous invocations.

        Args:
            submit_time_after: Include invocations submitted after this time.
            submit_time_before: Include invocations submitted before this time.
            status_equals: Filter invocations by status.
            max_results: The maximum number of invocations to return in one page of results.
            next_token: Specify the pagination token from a previous request to retrieve the next page of results.
            sort_by: How to sort the response.
            sort_order: The sorting order for the response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_async_invokes(
                submit_time_after=submit_time_after,
                submit_time_before=submit_time_before,
                status_equals=status_equals,
                max_results=max_results,
                next_token=next_token,
                sort_by=sort_by,
                sort_order=sort_order,
                request_options=request_options,
            ),
        )

    async def start_async_invoke(
        self,
        *,
        body: AsyncInvokeRequest | AsyncInvokeRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartAsyncInvokeResponse:
        """Starts an asynchronous invocation. This operation requires permission for the bedrock:InvokeModel action. To
        deny all inference access to resources that you specify in the modelId field, you need to deny access to the
        bedrock:InvokeModel and bedrock:InvokeModelWithResponseStream actions. Doing this also denies access to the
        resource through the Converse API actions (Converse and ConverseStream). For more information see Deny access
        for inference on specific models.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ServiceQuotaExceededException; ValidationException
                InternalServerException ResourceNotFoundException ServiceUnavailableException ThrottlingException
                ``error`` is ``ConflictException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerException | ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.start_async_invoke(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncAsyncInvokeWithRawResponse:
        return self._with_raw_response


class AsyncInvokeWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_async_invoke(
        self, invocation_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetAsyncInvokeResponse, GetAsyncInvokeErrorBody]:
        """Retrieve information about an asynchronous invocation.

        Args:
            invocation_arn: The invocation's ARN.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_async_invoke_api("/async-invoke/{invocationArn}"),
            path_params=[param[str]("invocationArn", invocation_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetAsyncInvokeResponse],
            error_mapper=get_async_invoke_error_mapper,
            request_options=request_options,
        )

    def list_async_invokes(
        self,
        *,
        submit_time_after: RFC3339DateTime | None = None,
        submit_time_before: RFC3339DateTime | None = None,
        status_equals: StatusEqualsOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        sort_by: SortByAmazonBedrockAsyncInvokeApiOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAsyncInvokesResponse, ListAsyncInvokesErrorBody]:
        """Lists asynchronous invocations.

        Args:
            submit_time_after: Include invocations submitted after this time.
            submit_time_before: Include invocations submitted before this time.
            status_equals: Filter invocations by status.
            max_results: The maximum number of invocations to return in one page of results.
            next_token: Specify the pagination token from a previous request to retrieve the next page of results.
            sort_by: How to sort the response.
            sort_order: The sorting order for the response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_async_invoke_api("/async-invoke"),
            query_params=[
                param[RFC3339DateTime | None]("submitTimeAfter", submit_time_after),
                param[RFC3339DateTime | None]("submitTimeBefore", submit_time_before),
                param[StatusEqualsOrStr | None]("statusEquals", status_equals),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[SortByAmazonBedrockAsyncInvokeApiOrStr | None]("sortBy", sort_by),
                param[SortOrderOrStr | None]("sortOrder", sort_order),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAsyncInvokesResponse],
            error_mapper=list_async_invokes_error_mapper,
            request_options=request_options,
        )

    def start_async_invoke(
        self,
        *,
        body: AsyncInvokeRequest | AsyncInvokeRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartAsyncInvokeResponse, StartAsyncInvokeErrorBody]:
        """Starts an asynchronous invocation. This operation requires permission for the bedrock:InvokeModel action. To
        deny all inference access to resources that you specify in the modelId field, you need to deny access to the
        bedrock:InvokeModel and bedrock:InvokeModelWithResponseStream actions. Doing this also denies access to the
        resource through the Converse API actions (Converse and ConverseStream). For more information see Deny access
        for inference on specific models.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_async_invoke_api("/async-invoke"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AsyncInvokeRequest | AsyncInvokeRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartAsyncInvokeResponse],
            error_mapper=start_async_invoke_error_mapper,
            request_options=request_options,
        )


class AsyncAsyncInvokeWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_async_invoke(
        self, invocation_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetAsyncInvokeResponse, GetAsyncInvokeErrorBody]:
        """Retrieve information about an asynchronous invocation.

        Args:
            invocation_arn: The invocation's ARN.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_async_invoke_api("/async-invoke/{invocationArn}"),
            path_params=[param[str]("invocationArn", invocation_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetAsyncInvokeResponse],
            error_mapper=get_async_invoke_error_mapper,
            request_options=request_options,
        )

    async def list_async_invokes(
        self,
        *,
        submit_time_after: RFC3339DateTime | None = None,
        submit_time_before: RFC3339DateTime | None = None,
        status_equals: StatusEqualsOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        sort_by: SortByAmazonBedrockAsyncInvokeApiOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAsyncInvokesResponse, ListAsyncInvokesErrorBody]:
        """Lists asynchronous invocations.

        Args:
            submit_time_after: Include invocations submitted after this time.
            submit_time_before: Include invocations submitted before this time.
            status_equals: Filter invocations by status.
            max_results: The maximum number of invocations to return in one page of results.
            next_token: Specify the pagination token from a previous request to retrieve the next page of results.
            sort_by: How to sort the response.
            sort_order: The sorting order for the response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_async_invoke_api("/async-invoke"),
            query_params=[
                param[RFC3339DateTime | None]("submitTimeAfter", submit_time_after),
                param[RFC3339DateTime | None]("submitTimeBefore", submit_time_before),
                param[StatusEqualsOrStr | None]("statusEquals", status_equals),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[SortByAmazonBedrockAsyncInvokeApiOrStr | None]("sortBy", sort_by),
                param[SortOrderOrStr | None]("sortOrder", sort_order),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAsyncInvokesResponse],
            error_mapper=list_async_invokes_error_mapper,
            request_options=request_options,
        )

    async def start_async_invoke(
        self,
        *,
        body: AsyncInvokeRequest | AsyncInvokeRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartAsyncInvokeResponse, StartAsyncInvokeErrorBody]:
        """Starts an asynchronous invocation. This operation requires permission for the bedrock:InvokeModel action. To
        deny all inference access to resources that you specify in the modelId field, you need to deny access to the
        bedrock:InvokeModel and bedrock:InvokeModelWithResponseStream actions. Doing this also denies access to the
        resource through the Converse API actions (Converse and ConverseStream). For more information see Deny access
        for inference on specific models.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_async_invoke_api("/async-invoke"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AsyncInvokeRequest | AsyncInvokeRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartAsyncInvokeResponse],
            error_mapper=start_async_invoke_error_mapper,
            request_options=request_options,
        )
