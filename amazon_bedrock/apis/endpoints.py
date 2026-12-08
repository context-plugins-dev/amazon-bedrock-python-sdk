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
from ..errors.create_harness_endpoint_error import CreateHarnessEndpointErrorBody, create_harness_endpoint_error_mapper
from ..errors.delete_harness_endpoint_error import DeleteHarnessEndpointErrorBody, delete_harness_endpoint_error_mapper
from ..errors.get_harness_endpoint_error import GetHarnessEndpointErrorBody, get_harness_endpoint_error_mapper
from ..errors.list_harness_endpoints_error import ListHarnessEndpointsErrorBody, list_harness_endpoints_error_mapper
from ..errors.update_harness_endpoint_error import UpdateHarnessEndpointErrorBody, update_harness_endpoint_error_mapper
from ..models.create_harness_endpoint_response import CreateHarnessEndpointResponse
from ..models.delete_harness_endpoint_response import DeleteHarnessEndpointResponse
from ..models.get_harness_endpoint_response import GetHarnessEndpointResponse
from ..models.harnesses_endpoints_request import HarnessesEndpointsRequest, HarnessesEndpointsRequestDict
from ..models.harnesses_endpoints_request_update_harness_endpoint import (
    HarnessesEndpointsRequestUpdateHarnessEndpoint,
    HarnessesEndpointsRequestUpdateHarnessEndpointDict,
)
from ..models.list_harness_endpoints_response import ListHarnessEndpointsResponse
from ..models.update_harness_endpoint_response import UpdateHarnessEndpointResponse
from ..server.server import Server


class Endpoints:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = EndpointsWithRawResponse(client, server, auth)

    def create_harness_endpoint(
        self,
        harness_id: str,
        *,
        body: HarnessesEndpointsRequest | HarnessesEndpointsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateHarnessEndpointResponse:
        """Operation to create a harness endpoint.

        Args:
            harness_id: The ID of the harness to create an endpoint for.
            body: The request body.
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
            self._with_raw_response.create_harness_endpoint(harness_id, body=body, request_options=request_options)
        )

    def delete_harness_endpoint(
        self,
        harness_id: str,
        endpoint_name: str,
        *,
        client_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeleteHarnessEndpointResponse:
        """Operation to delete a harness endpoint.

        Args:
            harness_id: The ID of the harness that the endpoint belongs to.
            endpoint_name: The name of the endpoint to delete.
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
            self._with_raw_response.delete_harness_endpoint(
                harness_id, endpoint_name, client_token=client_token, request_options=request_options
            ),
        )

    def get_harness_endpoint(
        self, harness_id: str, endpoint_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetHarnessEndpointResponse:
        """Operation to get a single harness endpoint.

        Args:
            harness_id: The ID of the harness that the endpoint belongs to.
            endpoint_name: The name of the endpoint to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_harness_endpoint(harness_id, endpoint_name, request_options=request_options)
        )

    def list_harness_endpoints(
        self,
        harness_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListHarnessEndpointsResponse:
        """Operation to list the endpoints of a harness.

        Args:
            harness_id: The ID of the harness whose endpoints are listed.
            max_results: The maximum number of results to return in a single call.
            next_token: The token for the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_harness_endpoints(
                harness_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def update_harness_endpoint(
        self,
        harness_id: str,
        endpoint_name: str,
        *,
        body: (
            HarnessesEndpointsRequestUpdateHarnessEndpoint | HarnessesEndpointsRequestUpdateHarnessEndpointDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateHarnessEndpointResponse:
        """Operation to update a harness endpoint.

        Args:
            harness_id: The ID of the harness that the endpoint belongs to.
            endpoint_name: The name of the endpoint to update.
            body: The request body.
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
            self._with_raw_response.update_harness_endpoint(
                harness_id, endpoint_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> EndpointsWithRawResponse:
        return self._with_raw_response


class AsyncEndpoints:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncEndpointsWithRawResponse(client, server, auth)

    async def create_harness_endpoint(
        self,
        harness_id: str,
        *,
        body: HarnessesEndpointsRequest | HarnessesEndpointsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateHarnessEndpointResponse:
        """Operation to create a harness endpoint.

        Args:
            harness_id: The ID of the harness to create an endpoint for.
            body: The request body.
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
            await self._with_raw_response.create_harness_endpoint(
                harness_id, body=body, request_options=request_options
            ),
        )

    async def delete_harness_endpoint(
        self,
        harness_id: str,
        endpoint_name: str,
        *,
        client_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteHarnessEndpointResponse:
        """Operation to delete a harness endpoint.

        Args:
            harness_id: The ID of the harness that the endpoint belongs to.
            endpoint_name: The name of the endpoint to delete.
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
            await self._with_raw_response.delete_harness_endpoint(
                harness_id, endpoint_name, client_token=client_token, request_options=request_options
            ),
        )

    async def get_harness_endpoint(
        self, harness_id: str, endpoint_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetHarnessEndpointResponse:
        """Operation to get a single harness endpoint.

        Args:
            harness_id: The ID of the harness that the endpoint belongs to.
            endpoint_name: The name of the endpoint to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_harness_endpoint(
                harness_id, endpoint_name, request_options=request_options
            ),
        )

    async def list_harness_endpoints(
        self,
        harness_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListHarnessEndpointsResponse:
        """Operation to list the endpoints of a harness.

        Args:
            harness_id: The ID of the harness whose endpoints are listed.
            max_results: The maximum number of results to return in a single call.
            next_token: The token for the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_harness_endpoints(
                harness_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def update_harness_endpoint(
        self,
        harness_id: str,
        endpoint_name: str,
        *,
        body: (
            HarnessesEndpointsRequestUpdateHarnessEndpoint | HarnessesEndpointsRequestUpdateHarnessEndpointDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateHarnessEndpointResponse:
        """Operation to update a harness endpoint.

        Args:
            harness_id: The ID of the harness that the endpoint belongs to.
            endpoint_name: The name of the endpoint to update.
            body: The request body.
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
            await self._with_raw_response.update_harness_endpoint(
                harness_id, endpoint_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncEndpointsWithRawResponse:
        return self._with_raw_response


class EndpointsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_harness_endpoint(
        self,
        harness_id: str,
        *,
        body: HarnessesEndpointsRequest | HarnessesEndpointsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateHarnessEndpointResponse, CreateHarnessEndpointErrorBody]:
        """Operation to create a harness endpoint.

        Args:
            harness_id: The ID of the harness to create an endpoint for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/harnesses/{harnessId}/endpoints"),
            path_params=[param[str]("harnessId", harness_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[HarnessesEndpointsRequest | HarnessesEndpointsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateHarnessEndpointResponse],
            error_mapper=create_harness_endpoint_error_mapper,
            request_options=request_options,
        )

    def delete_harness_endpoint(
        self,
        harness_id: str,
        endpoint_name: str,
        *,
        client_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteHarnessEndpointResponse, DeleteHarnessEndpointErrorBody]:
        """Operation to delete a harness endpoint.

        Args:
            harness_id: The ID of the harness that the endpoint belongs to.
            endpoint_name: The name of the endpoint to delete.
            client_token: A unique, case-sensitive identifier to ensure idempotency of the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/harnesses/{harnessId}/endpoints/{endpointName}"
            ),
            path_params=[param[str]("harnessId", harness_id), param[str]("endpointName", endpoint_name)],
            query_params=[param[str | None]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteHarnessEndpointResponse],
            error_mapper=delete_harness_endpoint_error_mapper,
            request_options=request_options,
        )

    def get_harness_endpoint(
        self, harness_id: str, endpoint_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetHarnessEndpointResponse, GetHarnessEndpointErrorBody]:
        """Operation to get a single harness endpoint.

        Args:
            harness_id: The ID of the harness that the endpoint belongs to.
            endpoint_name: The name of the endpoint to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/harnesses/{harnessId}/endpoints/{endpointName}"
            ),
            path_params=[param[str]("harnessId", harness_id), param[str]("endpointName", endpoint_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetHarnessEndpointResponse],
            error_mapper=get_harness_endpoint_error_mapper,
            request_options=request_options,
        )

    def list_harness_endpoints(
        self,
        harness_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListHarnessEndpointsResponse, ListHarnessEndpointsErrorBody]:
        """Operation to list the endpoints of a harness.

        Args:
            harness_id: The ID of the harness whose endpoints are listed.
            max_results: The maximum number of results to return in a single call.
            next_token: The token for the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/harnesses/{harnessId}/endpoints"),
            path_params=[param[str]("harnessId", harness_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListHarnessEndpointsResponse],
            error_mapper=list_harness_endpoints_error_mapper,
            request_options=request_options,
        )

    def update_harness_endpoint(
        self,
        harness_id: str,
        endpoint_name: str,
        *,
        body: (
            HarnessesEndpointsRequestUpdateHarnessEndpoint | HarnessesEndpointsRequestUpdateHarnessEndpointDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateHarnessEndpointResponse, UpdateHarnessEndpointErrorBody]:
        """Operation to update a harness endpoint.

        Args:
            harness_id: The ID of the harness that the endpoint belongs to.
            endpoint_name: The name of the endpoint to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/harnesses/{harnessId}/endpoints/{endpointName}"
            ),
            path_params=[param[str]("harnessId", harness_id), param[str]("endpointName", endpoint_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    HarnessesEndpointsRequestUpdateHarnessEndpoint
                    | HarnessesEndpointsRequestUpdateHarnessEndpointDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateHarnessEndpointResponse],
            error_mapper=update_harness_endpoint_error_mapper,
            request_options=request_options,
        )


class AsyncEndpointsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_harness_endpoint(
        self,
        harness_id: str,
        *,
        body: HarnessesEndpointsRequest | HarnessesEndpointsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateHarnessEndpointResponse, CreateHarnessEndpointErrorBody]:
        """Operation to create a harness endpoint.

        Args:
            harness_id: The ID of the harness to create an endpoint for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/harnesses/{harnessId}/endpoints"),
            path_params=[param[str]("harnessId", harness_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[HarnessesEndpointsRequest | HarnessesEndpointsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateHarnessEndpointResponse],
            error_mapper=create_harness_endpoint_error_mapper,
            request_options=request_options,
        )

    async def delete_harness_endpoint(
        self,
        harness_id: str,
        endpoint_name: str,
        *,
        client_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteHarnessEndpointResponse, DeleteHarnessEndpointErrorBody]:
        """Operation to delete a harness endpoint.

        Args:
            harness_id: The ID of the harness that the endpoint belongs to.
            endpoint_name: The name of the endpoint to delete.
            client_token: A unique, case-sensitive identifier to ensure idempotency of the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/harnesses/{harnessId}/endpoints/{endpointName}"
            ),
            path_params=[param[str]("harnessId", harness_id), param[str]("endpointName", endpoint_name)],
            query_params=[param[str | None]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteHarnessEndpointResponse],
            error_mapper=delete_harness_endpoint_error_mapper,
            request_options=request_options,
        )

    async def get_harness_endpoint(
        self, harness_id: str, endpoint_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetHarnessEndpointResponse, GetHarnessEndpointErrorBody]:
        """Operation to get a single harness endpoint.

        Args:
            harness_id: The ID of the harness that the endpoint belongs to.
            endpoint_name: The name of the endpoint to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/harnesses/{harnessId}/endpoints/{endpointName}"
            ),
            path_params=[param[str]("harnessId", harness_id), param[str]("endpointName", endpoint_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetHarnessEndpointResponse],
            error_mapper=get_harness_endpoint_error_mapper,
            request_options=request_options,
        )

    async def list_harness_endpoints(
        self,
        harness_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListHarnessEndpointsResponse, ListHarnessEndpointsErrorBody]:
        """Operation to list the endpoints of a harness.

        Args:
            harness_id: The ID of the harness whose endpoints are listed.
            max_results: The maximum number of results to return in a single call.
            next_token: The token for the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/harnesses/{harnessId}/endpoints"),
            path_params=[param[str]("harnessId", harness_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListHarnessEndpointsResponse],
            error_mapper=list_harness_endpoints_error_mapper,
            request_options=request_options,
        )

    async def update_harness_endpoint(
        self,
        harness_id: str,
        endpoint_name: str,
        *,
        body: (
            HarnessesEndpointsRequestUpdateHarnessEndpoint | HarnessesEndpointsRequestUpdateHarnessEndpointDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateHarnessEndpointResponse, UpdateHarnessEndpointErrorBody]:
        """Operation to update a harness endpoint.

        Args:
            harness_id: The ID of the harness that the endpoint belongs to.
            endpoint_name: The name of the endpoint to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/harnesses/{harnessId}/endpoints/{endpointName}"
            ),
            path_params=[param[str]("harnessId", harness_id), param[str]("endpointName", endpoint_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    HarnessesEndpointsRequestUpdateHarnessEndpoint
                    | HarnessesEndpointsRequestUpdateHarnessEndpointDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateHarnessEndpointResponse],
            error_mapper=update_harness_endpoint_error_mapper,
            request_options=request_options,
        )
