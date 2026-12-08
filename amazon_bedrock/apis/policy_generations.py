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
from ..errors.get_policy_generation_error import GetPolicyGenerationErrorBody, get_policy_generation_error_mapper
from ..errors.list_policy_generations_error import ListPolicyGenerationsErrorBody, list_policy_generations_error_mapper
from ..errors.start_policy_generation_error import StartPolicyGenerationErrorBody, start_policy_generation_error_mapper
from ..models.get_policy_generation_response import GetPolicyGenerationResponse
from ..models.list_policy_generations_response import ListPolicyGenerationsResponse
from ..models.policy_engines_policy_generations_request import (
    PolicyEnginesPolicyGenerationsRequest,
    PolicyEnginesPolicyGenerationsRequestDict,
)
from ..models.start_policy_generation_response import StartPolicyGenerationResponse
from ..server.server import Server


class PolicyGenerations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PolicyGenerationsWithRawResponse(client, server, auth)

    def get_policy_generation(
        self, policy_generation_id: str, policy_engine_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetPolicyGenerationResponse:
        """Retrieves information about a policy generation request within the AgentCore Policy system. Policy generation
        converts natural language descriptions into Dogwood policy statements using AI-powered translation, enabling
        non-technical users to create policies.

        Args:
            policy_generation_id: The unique identifier of the policy generation request to be retrieved. This must be a
                valid generation ID from a previous StartPolicyGeneration call.
            policy_engine_id: The identifier of the policy engine associated with the policy generation request. This
                provides the context for the generation operation and schema validation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_policy_generation(
                policy_generation_id, policy_engine_id, request_options=request_options
            ),
        )

    def list_policy_generations(
        self,
        policy_engine_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListPolicyGenerationsResponse:
        """Retrieves a list of policy generation requests within the AgentCore Policy system. This operation supports
        pagination and filtering to help track and manage AI-powered policy generation operations.

        Args:
            policy_engine_id: The identifier of the policy engine whose policy generations to retrieve.
            next_token: A pagination token for retrieving additional policy generations when results are paginated.
            max_results: The maximum number of policy generations to return in a single response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_policy_generations(
                policy_engine_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def start_policy_generation(
        self,
        policy_engine_id: str,
        *,
        body: PolicyEnginesPolicyGenerationsRequest | PolicyEnginesPolicyGenerationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartPolicyGenerationResponse:
        """Initiates the AI-powered generation of Dogwood policies from natural language descriptions within the
        AgentCore Policy system. This feature enables both technical and non-technical users to create policies by
        describing their authorization requirements in plain English, which is then automatically translated into formal
        Dogwood policy statements. The generation process analyzes the natural language input along with the Gateway's
        tool context to produce validated policy options. Generated policy assets are automatically deleted after 7
        days, so you should review and create policies from the generated assets within this timeframe. Once created,
        policies are permanent and not subject to this expiration. Generated policies should be reviewed and tested in
        log-only mode before deploying to production. Use this when you want to describe policy intent naturally rather
        than learning Dogwood syntax, though generated policies may require refinement for complex scenarios.

        Args:
            policy_engine_id: The identifier of the policy engine that provides the context for policy generation. This
                engine's schema and tool context are used to ensure generated policies are valid and applicable.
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
            self._with_raw_response.start_policy_generation(
                policy_engine_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> PolicyGenerationsWithRawResponse:
        return self._with_raw_response


class AsyncPolicyGenerations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPolicyGenerationsWithRawResponse(client, server, auth)

    async def get_policy_generation(
        self,
        policy_generation_id: str,
        policy_engine_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetPolicyGenerationResponse:
        """Retrieves information about a policy generation request within the AgentCore Policy system. Policy generation
        converts natural language descriptions into Dogwood policy statements using AI-powered translation, enabling
        non-technical users to create policies.

        Args:
            policy_generation_id: The unique identifier of the policy generation request to be retrieved. This must be a
                valid generation ID from a previous StartPolicyGeneration call.
            policy_engine_id: The identifier of the policy engine associated with the policy generation request. This
                provides the context for the generation operation and schema validation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_policy_generation(
                policy_generation_id, policy_engine_id, request_options=request_options
            ),
        )

    async def list_policy_generations(
        self,
        policy_engine_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListPolicyGenerationsResponse:
        """Retrieves a list of policy generation requests within the AgentCore Policy system. This operation supports
        pagination and filtering to help track and manage AI-powered policy generation operations.

        Args:
            policy_engine_id: The identifier of the policy engine whose policy generations to retrieve.
            next_token: A pagination token for retrieving additional policy generations when results are paginated.
            max_results: The maximum number of policy generations to return in a single response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_policy_generations(
                policy_engine_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def start_policy_generation(
        self,
        policy_engine_id: str,
        *,
        body: PolicyEnginesPolicyGenerationsRequest | PolicyEnginesPolicyGenerationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartPolicyGenerationResponse:
        """Initiates the AI-powered generation of Dogwood policies from natural language descriptions within the
        AgentCore Policy system. This feature enables both technical and non-technical users to create policies by
        describing their authorization requirements in plain English, which is then automatically translated into formal
        Dogwood policy statements. The generation process analyzes the natural language input along with the Gateway's
        tool context to produce validated policy options. Generated policy assets are automatically deleted after 7
        days, so you should review and create policies from the generated assets within this timeframe. Once created,
        policies are permanent and not subject to this expiration. Generated policies should be reviewed and tested in
        log-only mode before deploying to production. Use this when you want to describe policy intent naturally rather
        than learning Dogwood syntax, though generated policies may require refinement for complex scenarios.

        Args:
            policy_engine_id: The identifier of the policy engine that provides the context for policy generation. This
                engine's schema and tool context are used to ensure generated policies are valid and applicable.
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
            await self._with_raw_response.start_policy_generation(
                policy_engine_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncPolicyGenerationsWithRawResponse:
        return self._with_raw_response


class PolicyGenerationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_policy_generation(
        self, policy_generation_id: str, policy_engine_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetPolicyGenerationResponse, GetPolicyGenerationErrorBody]:
        """Retrieves information about a policy generation request within the AgentCore Policy system. Policy generation
        converts natural language descriptions into Dogwood policy statements using AI-powered translation, enabling
        non-technical users to create policies.

        Args:
            policy_generation_id: The unique identifier of the policy generation request to be retrieved. This must be a
                valid generation ID from a previous StartPolicyGeneration call.
            policy_engine_id: The identifier of the policy engine associated with the policy generation request. This
                provides the context for the generation operation and schema validation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/policy-engines/{policyEngineId}/policy-generations/{policyGenerationId}"
            ),
            path_params=[
                param[str]("policyGenerationId", policy_generation_id),
                param[str]("policyEngineId", policy_engine_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetPolicyGenerationResponse],
            error_mapper=get_policy_generation_error_mapper,
            request_options=request_options,
        )

    def list_policy_generations(
        self,
        policy_engine_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPolicyGenerationsResponse, ListPolicyGenerationsErrorBody]:
        """Retrieves a list of policy generation requests within the AgentCore Policy system. This operation supports
        pagination and filtering to help track and manage AI-powered policy generation operations.

        Args:
            policy_engine_id: The identifier of the policy engine whose policy generations to retrieve.
            next_token: A pagination token for retrieving additional policy generations when results are paginated.
            max_results: The maximum number of policy generations to return in a single response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/policy-engines/{policyEngineId}/policy-generations"
            ),
            path_params=[param[str]("policyEngineId", policy_engine_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListPolicyGenerationsResponse],
            error_mapper=list_policy_generations_error_mapper,
            request_options=request_options,
        )

    def start_policy_generation(
        self,
        policy_engine_id: str,
        *,
        body: PolicyEnginesPolicyGenerationsRequest | PolicyEnginesPolicyGenerationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartPolicyGenerationResponse, StartPolicyGenerationErrorBody]:
        """Initiates the AI-powered generation of Dogwood policies from natural language descriptions within the
        AgentCore Policy system. This feature enables both technical and non-technical users to create policies by
        describing their authorization requirements in plain English, which is then automatically translated into formal
        Dogwood policy statements. The generation process analyzes the natural language input along with the Gateway's
        tool context to produce validated policy options. Generated policy assets are automatically deleted after 7
        days, so you should review and create policies from the generated assets within this timeframe. Once created,
        policies are permanent and not subject to this expiration. Generated policies should be reviewed and tested in
        log-only mode before deploying to production. Use this when you want to describe policy intent naturally rather
        than learning Dogwood syntax, though generated policies may require refinement for complex scenarios.

        Args:
            policy_engine_id: The identifier of the policy engine that provides the context for policy generation. This
                engine's schema and tool context are used to ensure generated policies are valid and applicable.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/policy-engines/{policyEngineId}/policy-generations"
            ),
            path_params=[param[str]("policyEngineId", policy_engine_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PolicyEnginesPolicyGenerationsRequest | PolicyEnginesPolicyGenerationsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartPolicyGenerationResponse],
            error_mapper=start_policy_generation_error_mapper,
            request_options=request_options,
        )


class AsyncPolicyGenerationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_policy_generation(
        self,
        policy_generation_id: str,
        policy_engine_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetPolicyGenerationResponse, GetPolicyGenerationErrorBody]:
        """Retrieves information about a policy generation request within the AgentCore Policy system. Policy generation
        converts natural language descriptions into Dogwood policy statements using AI-powered translation, enabling
        non-technical users to create policies.

        Args:
            policy_generation_id: The unique identifier of the policy generation request to be retrieved. This must be a
                valid generation ID from a previous StartPolicyGeneration call.
            policy_engine_id: The identifier of the policy engine associated with the policy generation request. This
                provides the context for the generation operation and schema validation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/policy-engines/{policyEngineId}/policy-generations/{policyGenerationId}"
            ),
            path_params=[
                param[str]("policyGenerationId", policy_generation_id),
                param[str]("policyEngineId", policy_engine_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetPolicyGenerationResponse],
            error_mapper=get_policy_generation_error_mapper,
            request_options=request_options,
        )

    async def list_policy_generations(
        self,
        policy_engine_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPolicyGenerationsResponse, ListPolicyGenerationsErrorBody]:
        """Retrieves a list of policy generation requests within the AgentCore Policy system. This operation supports
        pagination and filtering to help track and manage AI-powered policy generation operations.

        Args:
            policy_engine_id: The identifier of the policy engine whose policy generations to retrieve.
            next_token: A pagination token for retrieving additional policy generations when results are paginated.
            max_results: The maximum number of policy generations to return in a single response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/policy-engines/{policyEngineId}/policy-generations"
            ),
            path_params=[param[str]("policyEngineId", policy_engine_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListPolicyGenerationsResponse],
            error_mapper=list_policy_generations_error_mapper,
            request_options=request_options,
        )

    async def start_policy_generation(
        self,
        policy_engine_id: str,
        *,
        body: PolicyEnginesPolicyGenerationsRequest | PolicyEnginesPolicyGenerationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartPolicyGenerationResponse, StartPolicyGenerationErrorBody]:
        """Initiates the AI-powered generation of Dogwood policies from natural language descriptions within the
        AgentCore Policy system. This feature enables both technical and non-technical users to create policies by
        describing their authorization requirements in plain English, which is then automatically translated into formal
        Dogwood policy statements. The generation process analyzes the natural language input along with the Gateway's
        tool context to produce validated policy options. Generated policy assets are automatically deleted after 7
        days, so you should review and create policies from the generated assets within this timeframe. Once created,
        policies are permanent and not subject to this expiration. Generated policies should be reviewed and tested in
        log-only mode before deploying to production. Use this when you want to describe policy intent naturally rather
        than learning Dogwood syntax, though generated policies may require refinement for complex scenarios.

        Args:
            policy_engine_id: The identifier of the policy engine that provides the context for policy generation. This
                engine's schema and tool context are used to ensure generated policies are valid and applicable.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/policy-engines/{policyEngineId}/policy-generations"
            ),
            path_params=[param[str]("policyEngineId", policy_engine_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PolicyEnginesPolicyGenerationsRequest | PolicyEnginesPolicyGenerationsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartPolicyGenerationResponse],
            error_mapper=start_policy_generation_error_mapper,
            request_options=request_options,
        )
