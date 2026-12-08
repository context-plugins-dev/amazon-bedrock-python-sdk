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
from ..errors.create_flow_alias_error import CreateFlowAliasErrorBody, create_flow_alias_error_mapper
from ..errors.delete_flow_alias_error import DeleteFlowAliasErrorBody, delete_flow_alias_error_mapper
from ..errors.get_flow_alias_error import GetFlowAliasErrorBody, get_flow_alias_error_mapper
from ..errors.invoke_flow_error import InvokeFlowErrorBody, invoke_flow_error_mapper
from ..errors.list_flow_aliases_error import ListFlowAliasesErrorBody, list_flow_aliases_error_mapper
from ..errors.update_flow_alias_error import UpdateFlowAliasErrorBody, update_flow_alias_error_mapper
from ..models.create_flow_alias_response import CreateFlowAliasResponse
from ..models.delete_flow_alias_response import DeleteFlowAliasResponse
from ..models.flows_aliases_request import FlowsAliasesRequest, FlowsAliasesRequestDict
from ..models.flows_aliases_request_invoke_flow import FlowsAliasesRequestInvokeFlow, FlowsAliasesRequestInvokeFlowDict
from ..models.flows_aliases_request_update_flow_alias import (
    FlowsAliasesRequestUpdateFlowAlias,
    FlowsAliasesRequestUpdateFlowAliasDict,
)
from ..models.get_flow_alias_response import GetFlowAliasResponse
from ..models.invoke_flow_response import InvokeFlowResponse
from ..models.list_flow_aliases_response import ListFlowAliasesResponse
from ..models.update_flow_alias_response import UpdateFlowAliasResponse
from ..server.server import Server


class Aliases:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AliasesWithRawResponse(client, server, auth)

    def create_flow_alias(
        self,
        flow_identifier: str,
        *,
        body: FlowsAliasesRequest | FlowsAliasesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateFlowAliasResponse:
        """Creates an alias of a flow for deployment. For more information, see Deploy a flow in Amazon Bedrock in the
        Amazon Bedrock User Guide.

        Args:
            flow_identifier: The unique identifier of the flow for which to create an alias.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.create_flow_alias(flow_identifier, body=body, request_options=request_options)
        )

    def delete_flow_alias(
        self, flow_identifier: str, alias_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteFlowAliasResponse:
        """Deletes an alias of a flow.

        Args:
            flow_identifier: The unique identifier of the flow that the alias belongs to.
            alias_identifier: The unique identifier of the alias to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``BedrockAgentValidationException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_flow_alias(
                flow_identifier, alias_identifier, request_options=request_options
            ),
        )

    def get_flow_alias(
        self, flow_identifier: str, alias_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetFlowAliasResponse:
        """Retrieves information about a flow. For more information, see Deploy a flow in Amazon Bedrock in the Amazon
        Bedrock User Guide.

        Args:
            flow_identifier: The unique identifier of the flow that the alias belongs to.
            alias_identifier: The unique identifier of the alias for which to retrieve information.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_flow_alias(flow_identifier, alias_identifier, request_options=request_options)
        )

    def invoke_flow(
        self,
        flow_identifier: str,
        flow_alias_identifier: str,
        *,
        body: FlowsAliasesRequestInvokeFlow | FlowsAliasesRequestInvokeFlowDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> InvokeFlowResponse:
        """Invokes an alias of a flow to run the inputs that you specify and return the output of each node as a stream.
        If there's an error, the error is returned. For more information, see Test a flow in Amazon Bedrock in the
        Amazon Bedrock User Guide. The CLI doesn't support streaming operations in Amazon Bedrock, including InvokeFlow.

        Args:
            flow_identifier: The unique identifier of the flow.
            flow_alias_identifier: The unique identifier of the flow alias.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadGatewayException ConflictException DependencyFailedException
                InternalServerException ResourceNotFoundException ServiceQuotaExceededException; ValidationException
                ThrottlingException ``error`` is ``ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | DependencyFailedException | ThrottlingException |
                BedrockAgentRuntimeInternalServerException | BadGatewayException | RawError``."""
        return unwrap(
            self._with_raw_response.invoke_flow(
                flow_identifier, flow_alias_identifier, body=body, request_options=request_options
            ),
        )

    def list_flow_aliases(
        self,
        flow_identifier: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListFlowAliasesResponse:
        """Returns a list of aliases for a flow.

        Args:
            flow_identifier: The unique identifier of the flow for which aliases are being returned.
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
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_flow_aliases(
                flow_identifier, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def update_flow_alias(
        self,
        flow_identifier: str,
        alias_identifier: str,
        *,
        body: FlowsAliasesRequestUpdateFlowAlias | FlowsAliasesRequestUpdateFlowAliasDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateFlowAliasResponse:
        """Modifies the alias of a flow. Include both fields that you want to keep and ones that you want to change. For
        more information, see Deploy a flow in Amazon Bedrock in the Amazon Bedrock User Guide.

        Args:
            flow_identifier: The unique identifier of the flow.
            alias_identifier: The unique identifier of the alias.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.update_flow_alias(
                flow_identifier, alias_identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AliasesWithRawResponse:
        return self._with_raw_response


class AsyncAliases:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAliasesWithRawResponse(client, server, auth)

    async def create_flow_alias(
        self,
        flow_identifier: str,
        *,
        body: FlowsAliasesRequest | FlowsAliasesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateFlowAliasResponse:
        """Creates an alias of a flow for deployment. For more information, see Deploy a flow in Amazon Bedrock in the
        Amazon Bedrock User Guide.

        Args:
            flow_identifier: The unique identifier of the flow for which to create an alias.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.create_flow_alias(flow_identifier, body=body, request_options=request_options)
        )

    async def delete_flow_alias(
        self, flow_identifier: str, alias_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteFlowAliasResponse:
        """Deletes an alias of a flow.

        Args:
            flow_identifier: The unique identifier of the flow that the alias belongs to.
            alias_identifier: The unique identifier of the alias to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``BedrockAgentValidationException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_flow_alias(
                flow_identifier, alias_identifier, request_options=request_options
            ),
        )

    async def get_flow_alias(
        self, flow_identifier: str, alias_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetFlowAliasResponse:
        """Retrieves information about a flow. For more information, see Deploy a flow in Amazon Bedrock in the Amazon
        Bedrock User Guide.

        Args:
            flow_identifier: The unique identifier of the flow that the alias belongs to.
            alias_identifier: The unique identifier of the alias for which to retrieve information.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_flow_alias(
                flow_identifier, alias_identifier, request_options=request_options
            ),
        )

    async def invoke_flow(
        self,
        flow_identifier: str,
        flow_alias_identifier: str,
        *,
        body: FlowsAliasesRequestInvokeFlow | FlowsAliasesRequestInvokeFlowDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> InvokeFlowResponse:
        """Invokes an alias of a flow to run the inputs that you specify and return the output of each node as a stream.
        If there's an error, the error is returned. For more information, see Test a flow in Amazon Bedrock in the
        Amazon Bedrock User Guide. The CLI doesn't support streaming operations in Amazon Bedrock, including InvokeFlow.

        Args:
            flow_identifier: The unique identifier of the flow.
            flow_alias_identifier: The unique identifier of the flow alias.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadGatewayException ConflictException DependencyFailedException
                InternalServerException ResourceNotFoundException ServiceQuotaExceededException; ValidationException
                ThrottlingException ``error`` is ``ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | DependencyFailedException | ThrottlingException |
                BedrockAgentRuntimeInternalServerException | BadGatewayException | RawError``."""
        return unwrap(
            await self._with_raw_response.invoke_flow(
                flow_identifier, flow_alias_identifier, body=body, request_options=request_options
            ),
        )

    async def list_flow_aliases(
        self,
        flow_identifier: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListFlowAliasesResponse:
        """Returns a list of aliases for a flow.

        Args:
            flow_identifier: The unique identifier of the flow for which aliases are being returned.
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
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_flow_aliases(
                flow_identifier, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def update_flow_alias(
        self,
        flow_identifier: str,
        alias_identifier: str,
        *,
        body: FlowsAliasesRequestUpdateFlowAlias | FlowsAliasesRequestUpdateFlowAliasDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateFlowAliasResponse:
        """Modifies the alias of a flow. Include both fields that you want to keep and ones that you want to change. For
        more information, see Deploy a flow in Amazon Bedrock in the Amazon Bedrock User Guide.

        Args:
            flow_identifier: The unique identifier of the flow.
            alias_identifier: The unique identifier of the alias.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.update_flow_alias(
                flow_identifier, alias_identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncAliasesWithRawResponse:
        return self._with_raw_response


class AliasesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_flow_alias(
        self,
        flow_identifier: str,
        *,
        body: FlowsAliasesRequest | FlowsAliasesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateFlowAliasResponse, CreateFlowAliasErrorBody]:
        """Creates an alias of a flow for deployment. For more information, see Deploy a flow in Amazon Bedrock in the
        Amazon Bedrock User Guide.

        Args:
            flow_identifier: The unique identifier of the flow for which to create an alias.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/flows/{flowIdentifier}/aliases"),
            path_params=[param[str]("flowIdentifier", flow_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FlowsAliasesRequest | FlowsAliasesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateFlowAliasResponse],
            error_mapper=create_flow_alias_error_mapper,
            request_options=request_options,
        )

    def delete_flow_alias(
        self, flow_identifier: str, alias_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteFlowAliasResponse, DeleteFlowAliasErrorBody]:
        """Deletes an alias of a flow.

        Args:
            flow_identifier: The unique identifier of the flow that the alias belongs to.
            alias_identifier: The unique identifier of the alias to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/flows/{flowIdentifier}/aliases/{aliasIdentifier}"
            ),
            path_params=[
                param[str]("flowIdentifier", flow_identifier),
                param[str]("aliasIdentifier", alias_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteFlowAliasResponse],
            error_mapper=delete_flow_alias_error_mapper,
            request_options=request_options,
        )

    def get_flow_alias(
        self, flow_identifier: str, alias_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetFlowAliasResponse, GetFlowAliasErrorBody]:
        """Retrieves information about a flow. For more information, see Deploy a flow in Amazon Bedrock in the Amazon
        Bedrock User Guide.

        Args:
            flow_identifier: The unique identifier of the flow that the alias belongs to.
            alias_identifier: The unique identifier of the alias for which to retrieve information.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/flows/{flowIdentifier}/aliases/{aliasIdentifier}"
            ),
            path_params=[
                param[str]("flowIdentifier", flow_identifier),
                param[str]("aliasIdentifier", alias_identifier),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetFlowAliasResponse],
            error_mapper=get_flow_alias_error_mapper,
            request_options=request_options,
        )

    def invoke_flow(
        self,
        flow_identifier: str,
        flow_alias_identifier: str,
        *,
        body: FlowsAliasesRequestInvokeFlow | FlowsAliasesRequestInvokeFlowDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[InvokeFlowResponse, InvokeFlowErrorBody]:
        """Invokes an alias of a flow to run the inputs that you specify and return the output of each node as a stream.
        If there's an error, the error is returned. For more information, see Test a flow in Amazon Bedrock in the
        Amazon Bedrock User Guide. The CLI doesn't support streaming operations in Amazon Bedrock, including InvokeFlow.

        Args:
            flow_identifier: The unique identifier of the flow.
            flow_alias_identifier: The unique identifier of the flow alias.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/flows/{flowIdentifier}/aliases/{flowAliasIdentifier}"),
            path_params=[
                param[str]("flowIdentifier", flow_identifier),
                param[str]("flowAliasIdentifier", flow_alias_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FlowsAliasesRequestInvokeFlow | FlowsAliasesRequestInvokeFlowDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[InvokeFlowResponse],
            error_mapper=invoke_flow_error_mapper,
            request_options=request_options,
        )

    def list_flow_aliases(
        self,
        flow_identifier: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFlowAliasesResponse, ListFlowAliasesErrorBody]:
        """Returns a list of aliases for a flow.

        Args:
            flow_identifier: The unique identifier of the flow for which aliases are being returned.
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
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/flows/{flowIdentifier}/aliases"),
            path_params=[param[str]("flowIdentifier", flow_identifier)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListFlowAliasesResponse],
            error_mapper=list_flow_aliases_error_mapper,
            request_options=request_options,
        )

    def update_flow_alias(
        self,
        flow_identifier: str,
        alias_identifier: str,
        *,
        body: FlowsAliasesRequestUpdateFlowAlias | FlowsAliasesRequestUpdateFlowAliasDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateFlowAliasResponse, UpdateFlowAliasErrorBody]:
        """Modifies the alias of a flow. Include both fields that you want to keep and ones that you want to change. For
        more information, see Deploy a flow in Amazon Bedrock in the Amazon Bedrock User Guide.

        Args:
            flow_identifier: The unique identifier of the flow.
            alias_identifier: The unique identifier of the alias.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/flows/{flowIdentifier}/aliases/{aliasIdentifier}"
            ),
            path_params=[
                param[str]("flowIdentifier", flow_identifier),
                param[str]("aliasIdentifier", alias_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FlowsAliasesRequestUpdateFlowAlias | FlowsAliasesRequestUpdateFlowAliasDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateFlowAliasResponse],
            error_mapper=update_flow_alias_error_mapper,
            request_options=request_options,
        )


class AsyncAliasesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_flow_alias(
        self,
        flow_identifier: str,
        *,
        body: FlowsAliasesRequest | FlowsAliasesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateFlowAliasResponse, CreateFlowAliasErrorBody]:
        """Creates an alias of a flow for deployment. For more information, see Deploy a flow in Amazon Bedrock in the
        Amazon Bedrock User Guide.

        Args:
            flow_identifier: The unique identifier of the flow for which to create an alias.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/flows/{flowIdentifier}/aliases"),
            path_params=[param[str]("flowIdentifier", flow_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FlowsAliasesRequest | FlowsAliasesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateFlowAliasResponse],
            error_mapper=create_flow_alias_error_mapper,
            request_options=request_options,
        )

    async def delete_flow_alias(
        self, flow_identifier: str, alias_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteFlowAliasResponse, DeleteFlowAliasErrorBody]:
        """Deletes an alias of a flow.

        Args:
            flow_identifier: The unique identifier of the flow that the alias belongs to.
            alias_identifier: The unique identifier of the alias to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/flows/{flowIdentifier}/aliases/{aliasIdentifier}"
            ),
            path_params=[
                param[str]("flowIdentifier", flow_identifier),
                param[str]("aliasIdentifier", alias_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteFlowAliasResponse],
            error_mapper=delete_flow_alias_error_mapper,
            request_options=request_options,
        )

    async def get_flow_alias(
        self, flow_identifier: str, alias_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetFlowAliasResponse, GetFlowAliasErrorBody]:
        """Retrieves information about a flow. For more information, see Deploy a flow in Amazon Bedrock in the Amazon
        Bedrock User Guide.

        Args:
            flow_identifier: The unique identifier of the flow that the alias belongs to.
            alias_identifier: The unique identifier of the alias for which to retrieve information.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/flows/{flowIdentifier}/aliases/{aliasIdentifier}"
            ),
            path_params=[
                param[str]("flowIdentifier", flow_identifier),
                param[str]("aliasIdentifier", alias_identifier),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetFlowAliasResponse],
            error_mapper=get_flow_alias_error_mapper,
            request_options=request_options,
        )

    async def invoke_flow(
        self,
        flow_identifier: str,
        flow_alias_identifier: str,
        *,
        body: FlowsAliasesRequestInvokeFlow | FlowsAliasesRequestInvokeFlowDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[InvokeFlowResponse, InvokeFlowErrorBody]:
        """Invokes an alias of a flow to run the inputs that you specify and return the output of each node as a stream.
        If there's an error, the error is returned. For more information, see Test a flow in Amazon Bedrock in the
        Amazon Bedrock User Guide. The CLI doesn't support streaming operations in Amazon Bedrock, including InvokeFlow.

        Args:
            flow_identifier: The unique identifier of the flow.
            flow_alias_identifier: The unique identifier of the flow alias.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/flows/{flowIdentifier}/aliases/{flowAliasIdentifier}"),
            path_params=[
                param[str]("flowIdentifier", flow_identifier),
                param[str]("flowAliasIdentifier", flow_alias_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FlowsAliasesRequestInvokeFlow | FlowsAliasesRequestInvokeFlowDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[InvokeFlowResponse],
            error_mapper=invoke_flow_error_mapper,
            request_options=request_options,
        )

    async def list_flow_aliases(
        self,
        flow_identifier: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFlowAliasesResponse, ListFlowAliasesErrorBody]:
        """Returns a list of aliases for a flow.

        Args:
            flow_identifier: The unique identifier of the flow for which aliases are being returned.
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
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/flows/{flowIdentifier}/aliases"),
            path_params=[param[str]("flowIdentifier", flow_identifier)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListFlowAliasesResponse],
            error_mapper=list_flow_aliases_error_mapper,
            request_options=request_options,
        )

    async def update_flow_alias(
        self,
        flow_identifier: str,
        alias_identifier: str,
        *,
        body: FlowsAliasesRequestUpdateFlowAlias | FlowsAliasesRequestUpdateFlowAliasDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateFlowAliasResponse, UpdateFlowAliasErrorBody]:
        """Modifies the alias of a flow. Include both fields that you want to keep and ones that you want to change. For
        more information, see Deploy a flow in Amazon Bedrock in the Amazon Bedrock User Guide.

        Args:
            flow_identifier: The unique identifier of the flow.
            alias_identifier: The unique identifier of the alias.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/flows/{flowIdentifier}/aliases/{aliasIdentifier}"
            ),
            path_params=[
                param[str]("flowIdentifier", flow_identifier),
                param[str]("aliasIdentifier", alias_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FlowsAliasesRequestUpdateFlowAlias | FlowsAliasesRequestUpdateFlowAliasDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateFlowAliasResponse],
            error_mapper=update_flow_alias_error_mapper,
            request_options=request_options,
        )
