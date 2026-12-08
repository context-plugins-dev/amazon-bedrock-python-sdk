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
from ..errors.create_ab_test_error import CreateAbTestErrorBody, create_ab_test_error_mapper
from ..errors.delete_ab_test_error import DeleteAbTestErrorBody, delete_ab_test_error_mapper
from ..errors.get_ab_test_error import GetAbTestErrorBody, get_ab_test_error_mapper
from ..errors.list_ab_tests_error import ListAbTestsErrorBody, list_ab_tests_error_mapper
from ..errors.update_ab_test_error import UpdateAbTestErrorBody, update_ab_test_error_mapper
from ..models.ab_tests_request import AbTestsRequest, AbTestsRequestDict
from ..models.ab_tests_request_update_ab_test import AbTestsRequestUpdateAbTest, AbTestsRequestUpdateAbTestDict
from ..models.create_ab_test_response import CreateAbTestResponse
from ..models.delete_ab_test_response import DeleteAbTestResponse
from ..models.get_ab_test_response import GetAbTestResponse
from ..models.list_ab_tests_response import ListAbTestsResponse
from ..models.update_ab_test_response import UpdateAbTestResponse
from ..server.server import Server


class AbTests:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AbTestsWithRawResponse(client, server, auth)

    def create_ab_test(
        self,
        *,
        body: AbTestsRequest | AbTestsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateAbTestResponse:
        """Creates an A/B test for comparing agent configurations. A/B tests split traffic between a control variant and
        a treatment variant through a gateway, then evaluate performance using online evaluation configurations to
        determine which variant performs better.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException UnauthorizedException ValidationException ``error`` is
                ``BedrockAgentcoreValidationException | UnauthorizedException | ServiceQuotaExceededException |
                AccessDeniedException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.create_ab_test(body=body, request_options=request_options))

    def delete_ab_test(
        self, ab_test_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteAbTestResponse:
        """Deletes an A/B test and its associated gateway rules.

        Args:
            ab_test_id: The unique identifier of the A/B test to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException UnauthorizedException ValidationException ``error`` is
                ``BedrockAgentcoreValidationException | UnauthorizedException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.delete_ab_test(ab_test_id, request_options=request_options))

    def get_ab_test(self, ab_test_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetAbTestResponse:
        """Retrieves detailed information about an A/B test, including its configuration, status, and statistical
        results.

        Args:
            ab_test_id: The unique identifier of the A/B test to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                UnauthorizedException ValidationException ``error`` is ``BedrockAgentcoreValidationException |
                UnauthorizedException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_ab_test(ab_test_id, request_options=request_options))

    def list_ab_tests(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAbTestsResponse:
        """Lists all A/B tests in the account.

        Args:
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException UnauthorizedException
                ValidationException ``error`` is ``BedrockAgentcoreValidationException | UnauthorizedException |
                AccessDeniedException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_ab_tests(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def update_ab_test(
        self,
        ab_test_id: str,
        *,
        body: AbTestsRequestUpdateAbTest | AbTestsRequestUpdateAbTestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateAbTestResponse:
        """Updates an A/B test's configuration, including variants, traffic allocation, evaluation settings, or
        execution status.

        Args:
            ab_test_id: The unique identifier of the A/B test to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException UnauthorizedException ValidationException ``error`` is
                ``BedrockAgentcoreValidationException | UnauthorizedException | ServiceQuotaExceededException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.update_ab_test(ab_test_id, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AbTestsWithRawResponse:
        return self._with_raw_response


class AsyncAbTests:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAbTestsWithRawResponse(client, server, auth)

    async def create_ab_test(
        self,
        *,
        body: AbTestsRequest | AbTestsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateAbTestResponse:
        """Creates an A/B test for comparing agent configurations. A/B tests split traffic between a control variant and
        a treatment variant through a gateway, then evaluate performance using online evaluation configurations to
        determine which variant performs better.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException UnauthorizedException ValidationException ``error`` is
                ``BedrockAgentcoreValidationException | UnauthorizedException | ServiceQuotaExceededException |
                AccessDeniedException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.create_ab_test(body=body, request_options=request_options))

    async def delete_ab_test(
        self, ab_test_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteAbTestResponse:
        """Deletes an A/B test and its associated gateway rules.

        Args:
            ab_test_id: The unique identifier of the A/B test to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException UnauthorizedException ValidationException ``error`` is
                ``BedrockAgentcoreValidationException | UnauthorizedException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.delete_ab_test(ab_test_id, request_options=request_options))

    async def get_ab_test(
        self, ab_test_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetAbTestResponse:
        """Retrieves detailed information about an A/B test, including its configuration, status, and statistical
        results.

        Args:
            ab_test_id: The unique identifier of the A/B test to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                UnauthorizedException ValidationException ``error`` is ``BedrockAgentcoreValidationException |
                UnauthorizedException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_ab_test(ab_test_id, request_options=request_options))

    async def list_ab_tests(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAbTestsResponse:
        """Lists all A/B tests in the account.

        Args:
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException UnauthorizedException
                ValidationException ``error`` is ``BedrockAgentcoreValidationException | UnauthorizedException |
                AccessDeniedException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_ab_tests(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def update_ab_test(
        self,
        ab_test_id: str,
        *,
        body: AbTestsRequestUpdateAbTest | AbTestsRequestUpdateAbTestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateAbTestResponse:
        """Updates an A/B test's configuration, including variants, traffic allocation, evaluation settings, or
        execution status.

        Args:
            ab_test_id: The unique identifier of the A/B test to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException UnauthorizedException ValidationException ``error`` is
                ``BedrockAgentcoreValidationException | UnauthorizedException | ServiceQuotaExceededException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_ab_test(ab_test_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncAbTestsWithRawResponse:
        return self._with_raw_response


class AbTestsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_ab_test(
        self,
        *,
        body: AbTestsRequest | AbTestsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAbTestResponse, CreateAbTestErrorBody]:
        """Creates an A/B test for comparing agent configurations. A/B tests split traffic between a control variant and
        a treatment variant through a gateway, then evaluate performance using online evaluation configurations to
        determine which variant performs better.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ab-tests"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AbTestsRequest | AbTestsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateAbTestResponse],
            error_mapper=create_ab_test_error_mapper,
            request_options=request_options,
        )

    def delete_ab_test(
        self, ab_test_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteAbTestResponse, DeleteAbTestErrorBody]:
        """Deletes an A/B test and its associated gateway rules.

        Args:
            ab_test_id: The unique identifier of the A/B test to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/ab-tests/{abTestId}"),
            path_params=[param[str]("abTestId", ab_test_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteAbTestResponse],
            error_mapper=delete_ab_test_error_mapper,
            request_options=request_options,
        )

    def get_ab_test(
        self, ab_test_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetAbTestResponse, GetAbTestErrorBody]:
        """Retrieves detailed information about an A/B test, including its configuration, status, and statistical
        results.

        Args:
            ab_test_id: The unique identifier of the A/B test to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ab-tests/{abTestId}"),
            path_params=[param[str]("abTestId", ab_test_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetAbTestResponse],
            error_mapper=get_ab_test_error_mapper,
            request_options=request_options,
        )

    def list_ab_tests(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAbTestsResponse, ListAbTestsErrorBody]:
        """Lists all A/B tests in the account.

        Args:
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ab-tests"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAbTestsResponse],
            error_mapper=list_ab_tests_error_mapper,
            request_options=request_options,
        )

    def update_ab_test(
        self,
        ab_test_id: str,
        *,
        body: AbTestsRequestUpdateAbTest | AbTestsRequestUpdateAbTestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAbTestResponse, UpdateAbTestErrorBody]:
        """Updates an A/B test's configuration, including variants, traffic allocation, evaluation settings, or
        execution status.

        Args:
            ab_test_id: The unique identifier of the A/B test to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/ab-tests/{abTestId}"),
            path_params=[param[str]("abTestId", ab_test_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AbTestsRequestUpdateAbTest | AbTestsRequestUpdateAbTestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateAbTestResponse],
            error_mapper=update_ab_test_error_mapper,
            request_options=request_options,
        )


class AsyncAbTestsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_ab_test(
        self,
        *,
        body: AbTestsRequest | AbTestsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAbTestResponse, CreateAbTestErrorBody]:
        """Creates an A/B test for comparing agent configurations. A/B tests split traffic between a control variant and
        a treatment variant through a gateway, then evaluate performance using online evaluation configurations to
        determine which variant performs better.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ab-tests"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AbTestsRequest | AbTestsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateAbTestResponse],
            error_mapper=create_ab_test_error_mapper,
            request_options=request_options,
        )

    async def delete_ab_test(
        self, ab_test_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteAbTestResponse, DeleteAbTestErrorBody]:
        """Deletes an A/B test and its associated gateway rules.

        Args:
            ab_test_id: The unique identifier of the A/B test to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/ab-tests/{abTestId}"),
            path_params=[param[str]("abTestId", ab_test_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteAbTestResponse],
            error_mapper=delete_ab_test_error_mapper,
            request_options=request_options,
        )

    async def get_ab_test(
        self, ab_test_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetAbTestResponse, GetAbTestErrorBody]:
        """Retrieves detailed information about an A/B test, including its configuration, status, and statistical
        results.

        Args:
            ab_test_id: The unique identifier of the A/B test to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ab-tests/{abTestId}"),
            path_params=[param[str]("abTestId", ab_test_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetAbTestResponse],
            error_mapper=get_ab_test_error_mapper,
            request_options=request_options,
        )

    async def list_ab_tests(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAbTestsResponse, ListAbTestsErrorBody]:
        """Lists all A/B tests in the account.

        Args:
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ab-tests"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAbTestsResponse],
            error_mapper=list_ab_tests_error_mapper,
            request_options=request_options,
        )

    async def update_ab_test(
        self,
        ab_test_id: str,
        *,
        body: AbTestsRequestUpdateAbTest | AbTestsRequestUpdateAbTestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAbTestResponse, UpdateAbTestErrorBody]:
        """Updates an A/B test's configuration, including variants, traffic allocation, evaluation settings, or
        execution status.

        Args:
            ab_test_id: The unique identifier of the A/B test to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/ab-tests/{abTestId}"),
            path_params=[param[str]("abTestId", ab_test_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AbTestsRequestUpdateAbTest | AbTestsRequestUpdateAbTestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateAbTestResponse],
            error_mapper=update_ab_test_error_mapper,
            request_options=request_options,
        )
