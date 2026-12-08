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
from ..errors.create_flow_error import CreateFlowErrorBody, create_flow_error_mapper
from ..errors.delete_flow_error import DeleteFlowErrorBody, delete_flow_error_mapper
from ..errors.get_flow_error import GetFlowErrorBody, get_flow_error_mapper
from ..errors.list_flows_error import ListFlowsErrorBody, list_flows_error_mapper
from ..errors.prepare_flow_error import PrepareFlowErrorBody, prepare_flow_error_mapper
from ..errors.update_flow_error import UpdateFlowErrorBody, update_flow_error_mapper
from ..errors.validate_flow_definition_error import (
    ValidateFlowDefinitionErrorBody,
    validate_flow_definition_error_mapper,
)
from ..models.create_flow_response import CreateFlowResponse
from ..models.delete_flow_response import DeleteFlowResponse
from ..models.enums.included_data import IncludedDataOrStr
from ..models.flows_request import FlowsRequest, FlowsRequestDict
from ..models.flows_request_create_flow import FlowsRequestCreateFlow, FlowsRequestCreateFlowDict
from ..models.get_flow_response import GetFlowResponse
from ..models.list_flows_response import ListFlowsResponse
from ..models.loop_flow_node_configuration import LoopFlowNodeConfiguration, LoopFlowNodeConfigurationDict
from ..models.prepare_flow_response import PrepareFlowResponse
from ..models.update_flow_response import UpdateFlowResponse
from ..models.validate_flow_definition_response import ValidateFlowDefinitionResponse
from ..server.server import Server


class Flows:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = FlowsWithRawResponse(client, server, auth)

    def create_flow(
        self,
        *,
        body: FlowsRequestCreateFlow | FlowsRequestCreateFlowDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateFlowResponse:
        """Creates a prompt flow that you can use to send an input through various steps to yield an output. Configure
        nodes, each of which corresponds to a step of the flow, and create connections between the nodes to create paths
        to different outputs. For more information, see How it works and Create a flow in Amazon Bedrock in the Amazon
        Bedrock User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``BedrockAgentValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_flow(body=body, request_options=request_options))

    def delete_flow(
        self,
        flow_identifier: str,
        *,
        skip_resource_in_use_check: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeleteFlowResponse:
        """Deletes a flow.

        Args:
            flow_identifier: The unique identifier of the flow.
            skip_resource_in_use_check: By default, this value is false and deletion is stopped if the resource is in
                use. If you set it to true, the resource will be deleted even if the resource is in use.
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
            self._with_raw_response.delete_flow(
                flow_identifier, skip_resource_in_use_check=skip_resource_in_use_check, request_options=request_options
            ),
        )

    def get_flow(
        self,
        flow_identifier: str,
        *,
        included_data: IncludedDataOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetFlowResponse:
        """Retrieves information about a flow. For more information, see Manage a flow in Amazon Bedrock in the Amazon
        Bedrock User Guide.

        Args:
            flow_identifier: The unique identifier of the flow.
            included_data: Controls the scope of data returned. Set to METADATA_ONLY to return only resource metadata.
                Set to ALL_DATA or omit this field to return the full response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_flow(
                flow_identifier, included_data=included_data, request_options=request_options
            ),
        )

    def list_flows(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListFlowsResponse:
        """Returns a list of flows and information about each flow. For more information, see Manage a flow in Amazon
        Bedrock in the Amazon Bedrock User Guide.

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
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentValidationException | AccessDeniedException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_flows(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def prepare_flow(
        self, flow_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> PrepareFlowResponse:
        """Prepares the DRAFT version of a flow so that it can be invoked. For more information, see Test a flow in
        Amazon Bedrock in the Amazon Bedrock User Guide.

        Args:
            flow_identifier: The unique identifier of the flow.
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
        return unwrap(self._with_raw_response.prepare_flow(flow_identifier, request_options=request_options))

    def update_flow(
        self,
        flow_identifier: str,
        *,
        body: FlowsRequest | FlowsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateFlowResponse:
        """Modifies a flow. Include both fields that you want to keep and fields that you want to change. For more
        information, see How it works and Create a flow in Amazon Bedrock in the Amazon Bedrock User Guide.

        Args:
            flow_identifier: The unique identifier of the flow.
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
        return unwrap(self._with_raw_response.update_flow(flow_identifier, body=body, request_options=request_options))

    def validate_flow_definition(
        self,
        *,
        body: LoopFlowNodeConfiguration | LoopFlowNodeConfigurationDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ValidateFlowDefinitionResponse:
        """Validates the definition of a flow.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentValidationException | AccessDeniedException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.validate_flow_definition(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> FlowsWithRawResponse:
        return self._with_raw_response


class AsyncFlows:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncFlowsWithRawResponse(client, server, auth)

    async def create_flow(
        self,
        *,
        body: FlowsRequestCreateFlow | FlowsRequestCreateFlowDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateFlowResponse:
        """Creates a prompt flow that you can use to send an input through various steps to yield an output. Configure
        nodes, each of which corresponds to a step of the flow, and create connections between the nodes to create paths
        to different outputs. For more information, see How it works and Create a flow in Amazon Bedrock in the Amazon
        Bedrock User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``BedrockAgentValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.create_flow(body=body, request_options=request_options))

    async def delete_flow(
        self,
        flow_identifier: str,
        *,
        skip_resource_in_use_check: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteFlowResponse:
        """Deletes a flow.

        Args:
            flow_identifier: The unique identifier of the flow.
            skip_resource_in_use_check: By default, this value is false and deletion is stopped if the resource is in
                use. If you set it to true, the resource will be deleted even if the resource is in use.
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
            await self._with_raw_response.delete_flow(
                flow_identifier, skip_resource_in_use_check=skip_resource_in_use_check, request_options=request_options
            ),
        )

    async def get_flow(
        self,
        flow_identifier: str,
        *,
        included_data: IncludedDataOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetFlowResponse:
        """Retrieves information about a flow. For more information, see Manage a flow in Amazon Bedrock in the Amazon
        Bedrock User Guide.

        Args:
            flow_identifier: The unique identifier of the flow.
            included_data: Controls the scope of data returned. Set to METADATA_ONLY to return only resource metadata.
                Set to ALL_DATA or omit this field to return the full response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_flow(
                flow_identifier, included_data=included_data, request_options=request_options
            ),
        )

    async def list_flows(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListFlowsResponse:
        """Returns a list of flows and information about each flow. For more information, see Manage a flow in Amazon
        Bedrock in the Amazon Bedrock User Guide.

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
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentValidationException | AccessDeniedException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_flows(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def prepare_flow(
        self, flow_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> PrepareFlowResponse:
        """Prepares the DRAFT version of a flow so that it can be invoked. For more information, see Test a flow in
        Amazon Bedrock in the Amazon Bedrock User Guide.

        Args:
            flow_identifier: The unique identifier of the flow.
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
        return unwrap(await self._with_raw_response.prepare_flow(flow_identifier, request_options=request_options))

    async def update_flow(
        self,
        flow_identifier: str,
        *,
        body: FlowsRequest | FlowsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateFlowResponse:
        """Modifies a flow. Include both fields that you want to keep and fields that you want to change. For more
        information, see How it works and Create a flow in Amazon Bedrock in the Amazon Bedrock User Guide.

        Args:
            flow_identifier: The unique identifier of the flow.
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
            await self._with_raw_response.update_flow(flow_identifier, body=body, request_options=request_options)
        )

    async def validate_flow_definition(
        self,
        *,
        body: LoopFlowNodeConfiguration | LoopFlowNodeConfigurationDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ValidateFlowDefinitionResponse:
        """Validates the definition of a flow.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentValidationException | AccessDeniedException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.validate_flow_definition(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncFlowsWithRawResponse:
        return self._with_raw_response


class FlowsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_flow(
        self,
        *,
        body: FlowsRequestCreateFlow | FlowsRequestCreateFlowDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateFlowResponse, CreateFlowErrorBody]:
        """Creates a prompt flow that you can use to send an input through various steps to yield an output. Configure
        nodes, each of which corresponds to a step of the flow, and create connections between the nodes to create paths
        to different outputs. For more information, see How it works and Create a flow in Amazon Bedrock in the Amazon
        Bedrock User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/flows/"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FlowsRequestCreateFlow | FlowsRequestCreateFlowDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateFlowResponse],
            error_mapper=create_flow_error_mapper,
            request_options=request_options,
        )

    def delete_flow(
        self,
        flow_identifier: str,
        *,
        skip_resource_in_use_check: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteFlowResponse, DeleteFlowErrorBody]:
        """Deletes a flow.

        Args:
            flow_identifier: The unique identifier of the flow.
            skip_resource_in_use_check: By default, this value is false and deletion is stopped if the resource is in
                use. If you set it to true, the resource will be deleted even if the resource is in use.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/flows/{flowIdentifier}/"),
            path_params=[param[str]("flowIdentifier", flow_identifier)],
            query_params=[param[bool | None]("skipResourceInUseCheck", skip_resource_in_use_check)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteFlowResponse],
            error_mapper=delete_flow_error_mapper,
            request_options=request_options,
        )

    def get_flow(
        self,
        flow_identifier: str,
        *,
        included_data: IncludedDataOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetFlowResponse, GetFlowErrorBody]:
        """Retrieves information about a flow. For more information, see Manage a flow in Amazon Bedrock in the Amazon
        Bedrock User Guide.

        Args:
            flow_identifier: The unique identifier of the flow.
            included_data: Controls the scope of data returned. Set to METADATA_ONLY to return only resource metadata.
                Set to ALL_DATA or omit this field to return the full response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/flows/{flowIdentifier}/"),
            path_params=[param[str]("flowIdentifier", flow_identifier)],
            query_params=[param[IncludedDataOrStr | None]("includedData", included_data)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetFlowResponse],
            error_mapper=get_flow_error_mapper,
            request_options=request_options,
        )

    def list_flows(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFlowsResponse, ListFlowsErrorBody]:
        """Returns a list of flows and information about each flow. For more information, see Manage a flow in Amazon
        Bedrock in the Amazon Bedrock User Guide.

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
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/flows/"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListFlowsResponse],
            error_mapper=list_flows_error_mapper,
            request_options=request_options,
        )

    def prepare_flow(
        self, flow_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[PrepareFlowResponse, PrepareFlowErrorBody]:
        """Prepares the DRAFT version of a flow so that it can be invoked. For more information, see Test a flow in
        Amazon Bedrock in the Amazon Bedrock User Guide.

        Args:
            flow_identifier: The unique identifier of the flow.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/flows/{flowIdentifier}/"),
            path_params=[param[str]("flowIdentifier", flow_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[PrepareFlowResponse],
            error_mapper=prepare_flow_error_mapper,
            request_options=request_options,
        )

    def update_flow(
        self,
        flow_identifier: str,
        *,
        body: FlowsRequest | FlowsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateFlowResponse, UpdateFlowErrorBody]:
        """Modifies a flow. Include both fields that you want to keep and fields that you want to change. For more
        information, see How it works and Create a flow in Amazon Bedrock in the Amazon Bedrock User Guide.

        Args:
            flow_identifier: The unique identifier of the flow.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/flows/{flowIdentifier}/"),
            path_params=[param[str]("flowIdentifier", flow_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FlowsRequest | FlowsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateFlowResponse],
            error_mapper=update_flow_error_mapper,
            request_options=request_options,
        )

    def validate_flow_definition(
        self,
        *,
        body: LoopFlowNodeConfiguration | LoopFlowNodeConfigurationDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ValidateFlowDefinitionResponse, ValidateFlowDefinitionErrorBody]:
        """Validates the definition of a flow.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/flows/validate-definition"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[LoopFlowNodeConfiguration | LoopFlowNodeConfigurationDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ValidateFlowDefinitionResponse],
            error_mapper=validate_flow_definition_error_mapper,
            request_options=request_options,
        )


class AsyncFlowsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_flow(
        self,
        *,
        body: FlowsRequestCreateFlow | FlowsRequestCreateFlowDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateFlowResponse, CreateFlowErrorBody]:
        """Creates a prompt flow that you can use to send an input through various steps to yield an output. Configure
        nodes, each of which corresponds to a step of the flow, and create connections between the nodes to create paths
        to different outputs. For more information, see How it works and Create a flow in Amazon Bedrock in the Amazon
        Bedrock User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/flows/"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FlowsRequestCreateFlow | FlowsRequestCreateFlowDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateFlowResponse],
            error_mapper=create_flow_error_mapper,
            request_options=request_options,
        )

    async def delete_flow(
        self,
        flow_identifier: str,
        *,
        skip_resource_in_use_check: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteFlowResponse, DeleteFlowErrorBody]:
        """Deletes a flow.

        Args:
            flow_identifier: The unique identifier of the flow.
            skip_resource_in_use_check: By default, this value is false and deletion is stopped if the resource is in
                use. If you set it to true, the resource will be deleted even if the resource is in use.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/flows/{flowIdentifier}/"),
            path_params=[param[str]("flowIdentifier", flow_identifier)],
            query_params=[param[bool | None]("skipResourceInUseCheck", skip_resource_in_use_check)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteFlowResponse],
            error_mapper=delete_flow_error_mapper,
            request_options=request_options,
        )

    async def get_flow(
        self,
        flow_identifier: str,
        *,
        included_data: IncludedDataOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetFlowResponse, GetFlowErrorBody]:
        """Retrieves information about a flow. For more information, see Manage a flow in Amazon Bedrock in the Amazon
        Bedrock User Guide.

        Args:
            flow_identifier: The unique identifier of the flow.
            included_data: Controls the scope of data returned. Set to METADATA_ONLY to return only resource metadata.
                Set to ALL_DATA or omit this field to return the full response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/flows/{flowIdentifier}/"),
            path_params=[param[str]("flowIdentifier", flow_identifier)],
            query_params=[param[IncludedDataOrStr | None]("includedData", included_data)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetFlowResponse],
            error_mapper=get_flow_error_mapper,
            request_options=request_options,
        )

    async def list_flows(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFlowsResponse, ListFlowsErrorBody]:
        """Returns a list of flows and information about each flow. For more information, see Manage a flow in Amazon
        Bedrock in the Amazon Bedrock User Guide.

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
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/flows/"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListFlowsResponse],
            error_mapper=list_flows_error_mapper,
            request_options=request_options,
        )

    async def prepare_flow(
        self, flow_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[PrepareFlowResponse, PrepareFlowErrorBody]:
        """Prepares the DRAFT version of a flow so that it can be invoked. For more information, see Test a flow in
        Amazon Bedrock in the Amazon Bedrock User Guide.

        Args:
            flow_identifier: The unique identifier of the flow.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/flows/{flowIdentifier}/"),
            path_params=[param[str]("flowIdentifier", flow_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[PrepareFlowResponse],
            error_mapper=prepare_flow_error_mapper,
            request_options=request_options,
        )

    async def update_flow(
        self,
        flow_identifier: str,
        *,
        body: FlowsRequest | FlowsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateFlowResponse, UpdateFlowErrorBody]:
        """Modifies a flow. Include both fields that you want to keep and fields that you want to change. For more
        information, see How it works and Create a flow in Amazon Bedrock in the Amazon Bedrock User Guide.

        Args:
            flow_identifier: The unique identifier of the flow.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/flows/{flowIdentifier}/"),
            path_params=[param[str]("flowIdentifier", flow_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FlowsRequest | FlowsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateFlowResponse],
            error_mapper=update_flow_error_mapper,
            request_options=request_options,
        )

    async def validate_flow_definition(
        self,
        *,
        body: LoopFlowNodeConfiguration | LoopFlowNodeConfigurationDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ValidateFlowDefinitionResponse, ValidateFlowDefinitionErrorBody]:
        """Validates the definition of a flow.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/flows/validate-definition"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[LoopFlowNodeConfiguration | LoopFlowNodeConfigurationDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ValidateFlowDefinitionResponse],
            error_mapper=validate_flow_definition_error_mapper,
            request_options=request_options,
        )
