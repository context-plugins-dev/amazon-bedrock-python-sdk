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
from ..errors.create_gateway_rule_error import CreateGatewayRuleErrorBody, create_gateway_rule_error_mapper
from ..errors.delete_gateway_rule_error import DeleteGatewayRuleErrorBody, delete_gateway_rule_error_mapper
from ..errors.get_gateway_rule_error import GetGatewayRuleErrorBody, get_gateway_rule_error_mapper
from ..errors.list_gateway_rules_error import ListGatewayRulesErrorBody, list_gateway_rules_error_mapper
from ..errors.update_gateway_rule_error import UpdateGatewayRuleErrorBody, update_gateway_rule_error_mapper
from ..models.create_gateway_rule_response import CreateGatewayRuleResponse
from ..models.delete_gateway_rule_response import DeleteGatewayRuleResponse
from ..models.gateways_rules_request import GatewaysRulesRequest, GatewaysRulesRequestDict
from ..models.gateways_rules_request_update_gateway_rule import (
    GatewaysRulesRequestUpdateGatewayRule,
    GatewaysRulesRequestUpdateGatewayRuleDict,
)
from ..models.get_gateway_rule_response import GetGatewayRuleResponse
from ..models.list_gateway_rules_response import ListGatewayRulesResponse
from ..models.update_gateway_rule_response import UpdateGatewayRuleResponse
from ..server.server import Server


class Rules:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RulesWithRawResponse(client, server, auth)

    def create_gateway_rule(
        self,
        gateway_identifier: str,
        *,
        body: GatewaysRulesRequest | GatewaysRulesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateGatewayRuleResponse:
        """Creates a rule for a gateway. Rules define conditions and actions that control how requests are routed and
        processed through the gateway, including principal-based access control and path-based routing.

        Args:
            gateway_identifier: The identifier of the gateway to create a rule for.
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
            self._with_raw_response.create_gateway_rule(gateway_identifier, body=body, request_options=request_options)
        )

    def delete_gateway_rule(
        self, gateway_identifier: str, rule_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteGatewayRuleResponse:
        """Deletes a gateway rule.

        Args:
            gateway_identifier: The identifier of the gateway containing the rule.
            rule_id: The unique identifier of the rule to delete.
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
            self._with_raw_response.delete_gateway_rule(gateway_identifier, rule_id, request_options=request_options)
        )

    def get_gateway_rule(
        self, gateway_identifier: str, rule_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetGatewayRuleResponse:
        """Retrieves detailed information about a specific gateway rule.

        Args:
            gateway_identifier: The identifier of the gateway containing the rule.
            rule_id: The unique identifier of the rule to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_gateway_rule(gateway_identifier, rule_id, request_options=request_options)
        )

    def list_gateway_rules(
        self,
        gateway_identifier: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListGatewayRulesResponse:
        """Lists all rules for a gateway.

        Args:
            gateway_identifier: The identifier of the gateway to list rules for.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: The pagination token from a previous request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_gateway_rules(
                gateway_identifier, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def update_gateway_rule(
        self,
        gateway_identifier: str,
        rule_id: str,
        *,
        body: GatewaysRulesRequestUpdateGatewayRule | GatewaysRulesRequestUpdateGatewayRuleDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateGatewayRuleResponse:
        """Updates a gateway rule's priority, conditions, actions, or description.

        Args:
            gateway_identifier: The identifier of the gateway containing the rule.
            rule_id: The unique identifier of the rule to update.
            body: The request body.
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
            self._with_raw_response.update_gateway_rule(
                gateway_identifier, rule_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> RulesWithRawResponse:
        return self._with_raw_response


class AsyncRules:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRulesWithRawResponse(client, server, auth)

    async def create_gateway_rule(
        self,
        gateway_identifier: str,
        *,
        body: GatewaysRulesRequest | GatewaysRulesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateGatewayRuleResponse:
        """Creates a rule for a gateway. Rules define conditions and actions that control how requests are routed and
        processed through the gateway, including principal-based access control and path-based routing.

        Args:
            gateway_identifier: The identifier of the gateway to create a rule for.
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
            await self._with_raw_response.create_gateway_rule(
                gateway_identifier, body=body, request_options=request_options
            ),
        )

    async def delete_gateway_rule(
        self, gateway_identifier: str, rule_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteGatewayRuleResponse:
        """Deletes a gateway rule.

        Args:
            gateway_identifier: The identifier of the gateway containing the rule.
            rule_id: The unique identifier of the rule to delete.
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
            await self._with_raw_response.delete_gateway_rule(
                gateway_identifier, rule_id, request_options=request_options
            ),
        )

    async def get_gateway_rule(
        self, gateway_identifier: str, rule_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetGatewayRuleResponse:
        """Retrieves detailed information about a specific gateway rule.

        Args:
            gateway_identifier: The identifier of the gateway containing the rule.
            rule_id: The unique identifier of the rule to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_gateway_rule(gateway_identifier, rule_id, request_options=request_options)
        )

    async def list_gateway_rules(
        self,
        gateway_identifier: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListGatewayRulesResponse:
        """Lists all rules for a gateway.

        Args:
            gateway_identifier: The identifier of the gateway to list rules for.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: The pagination token from a previous request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_gateway_rules(
                gateway_identifier, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def update_gateway_rule(
        self,
        gateway_identifier: str,
        rule_id: str,
        *,
        body: GatewaysRulesRequestUpdateGatewayRule | GatewaysRulesRequestUpdateGatewayRuleDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateGatewayRuleResponse:
        """Updates a gateway rule's priority, conditions, actions, or description.

        Args:
            gateway_identifier: The identifier of the gateway containing the rule.
            rule_id: The unique identifier of the rule to update.
            body: The request body.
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
            await self._with_raw_response.update_gateway_rule(
                gateway_identifier, rule_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncRulesWithRawResponse:
        return self._with_raw_response


class RulesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_gateway_rule(
        self,
        gateway_identifier: str,
        *,
        body: GatewaysRulesRequest | GatewaysRulesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateGatewayRuleResponse, CreateGatewayRuleErrorBody]:
        """Creates a rule for a gateway. Rules define conditions and actions that control how requests are routed and
        processed through the gateway, including principal-based access control and path-based routing.

        Args:
            gateway_identifier: The identifier of the gateway to create a rule for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/gateways/{gatewayIdentifier}/rules"
            ),
            path_params=[param[str]("gatewayIdentifier", gateway_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GatewaysRulesRequest | GatewaysRulesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateGatewayRuleResponse],
            error_mapper=create_gateway_rule_error_mapper,
            request_options=request_options,
        )

    def delete_gateway_rule(
        self, gateway_identifier: str, rule_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteGatewayRuleResponse, DeleteGatewayRuleErrorBody]:
        """Deletes a gateway rule.

        Args:
            gateway_identifier: The identifier of the gateway containing the rule.
            rule_id: The unique identifier of the rule to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/gateways/{gatewayIdentifier}/rules/{ruleId}"
            ),
            path_params=[param[str]("gatewayIdentifier", gateway_identifier), param[str]("ruleId", rule_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteGatewayRuleResponse],
            error_mapper=delete_gateway_rule_error_mapper,
            request_options=request_options,
        )

    def get_gateway_rule(
        self, gateway_identifier: str, rule_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetGatewayRuleResponse, GetGatewayRuleErrorBody]:
        """Retrieves detailed information about a specific gateway rule.

        Args:
            gateway_identifier: The identifier of the gateway containing the rule.
            rule_id: The unique identifier of the rule to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/gateways/{gatewayIdentifier}/rules/{ruleId}"
            ),
            path_params=[param[str]("gatewayIdentifier", gateway_identifier), param[str]("ruleId", rule_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetGatewayRuleResponse],
            error_mapper=get_gateway_rule_error_mapper,
            request_options=request_options,
        )

    def list_gateway_rules(
        self,
        gateway_identifier: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListGatewayRulesResponse, ListGatewayRulesErrorBody]:
        """Lists all rules for a gateway.

        Args:
            gateway_identifier: The identifier of the gateway to list rules for.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: The pagination token from a previous request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/gateways/{gatewayIdentifier}/rules"
            ),
            path_params=[param[str]("gatewayIdentifier", gateway_identifier)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListGatewayRulesResponse],
            error_mapper=list_gateway_rules_error_mapper,
            request_options=request_options,
        )

    def update_gateway_rule(
        self,
        gateway_identifier: str,
        rule_id: str,
        *,
        body: GatewaysRulesRequestUpdateGatewayRule | GatewaysRulesRequestUpdateGatewayRuleDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateGatewayRuleResponse, UpdateGatewayRuleErrorBody]:
        """Updates a gateway rule's priority, conditions, actions, or description.

        Args:
            gateway_identifier: The identifier of the gateway containing the rule.
            rule_id: The unique identifier of the rule to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/gateways/{gatewayIdentifier}/rules/{ruleId}"
            ),
            path_params=[param[str]("gatewayIdentifier", gateway_identifier), param[str]("ruleId", rule_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GatewaysRulesRequestUpdateGatewayRule | GatewaysRulesRequestUpdateGatewayRuleDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateGatewayRuleResponse],
            error_mapper=update_gateway_rule_error_mapper,
            request_options=request_options,
        )


class AsyncRulesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_gateway_rule(
        self,
        gateway_identifier: str,
        *,
        body: GatewaysRulesRequest | GatewaysRulesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateGatewayRuleResponse, CreateGatewayRuleErrorBody]:
        """Creates a rule for a gateway. Rules define conditions and actions that control how requests are routed and
        processed through the gateway, including principal-based access control and path-based routing.

        Args:
            gateway_identifier: The identifier of the gateway to create a rule for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/gateways/{gatewayIdentifier}/rules"
            ),
            path_params=[param[str]("gatewayIdentifier", gateway_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GatewaysRulesRequest | GatewaysRulesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateGatewayRuleResponse],
            error_mapper=create_gateway_rule_error_mapper,
            request_options=request_options,
        )

    async def delete_gateway_rule(
        self, gateway_identifier: str, rule_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteGatewayRuleResponse, DeleteGatewayRuleErrorBody]:
        """Deletes a gateway rule.

        Args:
            gateway_identifier: The identifier of the gateway containing the rule.
            rule_id: The unique identifier of the rule to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/gateways/{gatewayIdentifier}/rules/{ruleId}"
            ),
            path_params=[param[str]("gatewayIdentifier", gateway_identifier), param[str]("ruleId", rule_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteGatewayRuleResponse],
            error_mapper=delete_gateway_rule_error_mapper,
            request_options=request_options,
        )

    async def get_gateway_rule(
        self, gateway_identifier: str, rule_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetGatewayRuleResponse, GetGatewayRuleErrorBody]:
        """Retrieves detailed information about a specific gateway rule.

        Args:
            gateway_identifier: The identifier of the gateway containing the rule.
            rule_id: The unique identifier of the rule to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/gateways/{gatewayIdentifier}/rules/{ruleId}"
            ),
            path_params=[param[str]("gatewayIdentifier", gateway_identifier), param[str]("ruleId", rule_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetGatewayRuleResponse],
            error_mapper=get_gateway_rule_error_mapper,
            request_options=request_options,
        )

    async def list_gateway_rules(
        self,
        gateway_identifier: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListGatewayRulesResponse, ListGatewayRulesErrorBody]:
        """Lists all rules for a gateway.

        Args:
            gateway_identifier: The identifier of the gateway to list rules for.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: The pagination token from a previous request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/gateways/{gatewayIdentifier}/rules"
            ),
            path_params=[param[str]("gatewayIdentifier", gateway_identifier)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListGatewayRulesResponse],
            error_mapper=list_gateway_rules_error_mapper,
            request_options=request_options,
        )

    async def update_gateway_rule(
        self,
        gateway_identifier: str,
        rule_id: str,
        *,
        body: GatewaysRulesRequestUpdateGatewayRule | GatewaysRulesRequestUpdateGatewayRuleDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateGatewayRuleResponse, UpdateGatewayRuleErrorBody]:
        """Updates a gateway rule's priority, conditions, actions, or description.

        Args:
            gateway_identifier: The identifier of the gateway containing the rule.
            rule_id: The unique identifier of the rule to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/gateways/{gatewayIdentifier}/rules/{ruleId}"
            ),
            path_params=[param[str]("gatewayIdentifier", gateway_identifier), param[str]("ruleId", rule_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GatewaysRulesRequestUpdateGatewayRule | GatewaysRulesRequestUpdateGatewayRuleDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateGatewayRuleResponse],
            error_mapper=update_gateway_rule_error_mapper,
            request_options=request_options,
        )
