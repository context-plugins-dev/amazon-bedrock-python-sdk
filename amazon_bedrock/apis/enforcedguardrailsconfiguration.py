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
from ..errors.delete_enforced_guardrail_configuration_error import (
    DeleteEnforcedGuardrailConfigurationErrorBody,
    delete_enforced_guardrail_configuration_error_mapper,
)
from ..errors.list_enforced_guardrails_configuration_error import (
    ListEnforcedGuardrailsConfigurationErrorBody,
    list_enforced_guardrails_configuration_error_mapper,
)
from ..errors.put_enforced_guardrail_configuration_error import (
    PutEnforcedGuardrailConfigurationErrorBody,
    put_enforced_guardrail_configuration_error_mapper,
)
from ..models.enforced_guardrails_configuration_request import (
    EnforcedGuardrailsConfigurationRequest,
    EnforcedGuardrailsConfigurationRequestDict,
)
from ..models.list_enforced_guardrails_configuration_response import ListEnforcedGuardrailsConfigurationResponse
from ..models.put_enforced_guardrail_configuration_response import PutEnforcedGuardrailConfigurationResponse
from ..server.server import Server


class Enforcedguardrailsconfiguration:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = EnforcedguardrailsconfigurationWithRawResponse(client, server, auth)

    def delete_enforced_guardrail_configuration(
        self, config_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes the account-level enforced guardrail configuration.

        Args:
            config_id: Unique ID for the account enforced configuration.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_enforced_guardrail_configuration(config_id, request_options=request_options)
        )

    def list_enforced_guardrails_configuration(
        self, *, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ListEnforcedGuardrailsConfigurationResponse:
        """Lists the account-level enforced guardrail configurations.

        Args:
            next_token: Opaque continuation token of previous paginated response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_enforced_guardrails_configuration(
                next_token=next_token, request_options=request_options
            ),
        )

    def put_enforced_guardrail_configuration(
        self,
        *,
        body: EnforcedGuardrailsConfigurationRequest | EnforcedGuardrailsConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PutEnforcedGuardrailConfigurationResponse:
        """Sets the account-level enforced guardrail configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.put_enforced_guardrail_configuration(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> EnforcedguardrailsconfigurationWithRawResponse:
        return self._with_raw_response


class AsyncEnforcedguardrailsconfiguration:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncEnforcedguardrailsconfigurationWithRawResponse(client, server, auth)

    async def delete_enforced_guardrail_configuration(
        self, config_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes the account-level enforced guardrail configuration.

        Args:
            config_id: Unique ID for the account enforced configuration.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_enforced_guardrail_configuration(
                config_id, request_options=request_options
            ),
        )

    async def list_enforced_guardrails_configuration(
        self, *, next_token: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ListEnforcedGuardrailsConfigurationResponse:
        """Lists the account-level enforced guardrail configurations.

        Args:
            next_token: Opaque continuation token of previous paginated response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_enforced_guardrails_configuration(
                next_token=next_token, request_options=request_options
            ),
        )

    async def put_enforced_guardrail_configuration(
        self,
        *,
        body: EnforcedGuardrailsConfigurationRequest | EnforcedGuardrailsConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PutEnforcedGuardrailConfigurationResponse:
        """Sets the account-level enforced guardrail configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.put_enforced_guardrail_configuration(
                body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncEnforcedguardrailsconfigurationWithRawResponse:
        return self._with_raw_response


class EnforcedguardrailsconfigurationWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_enforced_guardrail_configuration(
        self, config_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteEnforcedGuardrailConfigurationErrorBody]:
        """Deletes the account-level enforced guardrail configuration.

        Args:
            config_id: Unique ID for the account enforced configuration.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/enforcedGuardrailsConfiguration/{configId}"
            ),
            path_params=[param[str]("configId", config_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_enforced_guardrail_configuration_error_mapper,
            request_options=request_options,
        )

    def list_enforced_guardrails_configuration(
        self, *, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ListEnforcedGuardrailsConfigurationResponse, ListEnforcedGuardrailsConfigurationErrorBody]:
        """Lists the account-level enforced guardrail configurations.

        Args:
            next_token: Opaque continuation token of previous paginated response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/enforcedGuardrailsConfiguration"
            ),
            query_params=[param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListEnforcedGuardrailsConfigurationResponse],
            error_mapper=list_enforced_guardrails_configuration_error_mapper,
            request_options=request_options,
        )

    def put_enforced_guardrail_configuration(
        self,
        *,
        body: EnforcedGuardrailsConfigurationRequest | EnforcedGuardrailsConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PutEnforcedGuardrailConfigurationResponse, PutEnforcedGuardrailConfigurationErrorBody]:
        """Sets the account-level enforced guardrail configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/enforcedGuardrailsConfiguration"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EnforcedGuardrailsConfigurationRequest | EnforcedGuardrailsConfigurationRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[PutEnforcedGuardrailConfigurationResponse],
            error_mapper=put_enforced_guardrail_configuration_error_mapper,
            request_options=request_options,
        )


class AsyncEnforcedguardrailsconfigurationWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_enforced_guardrail_configuration(
        self, config_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteEnforcedGuardrailConfigurationErrorBody]:
        """Deletes the account-level enforced guardrail configuration.

        Args:
            config_id: Unique ID for the account enforced configuration.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/enforcedGuardrailsConfiguration/{configId}"
            ),
            path_params=[param[str]("configId", config_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_enforced_guardrail_configuration_error_mapper,
            request_options=request_options,
        )

    async def list_enforced_guardrails_configuration(
        self, *, next_token: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ListEnforcedGuardrailsConfigurationResponse, ListEnforcedGuardrailsConfigurationErrorBody]:
        """Lists the account-level enforced guardrail configurations.

        Args:
            next_token: Opaque continuation token of previous paginated response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/enforcedGuardrailsConfiguration"
            ),
            query_params=[param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListEnforcedGuardrailsConfigurationResponse],
            error_mapper=list_enforced_guardrails_configuration_error_mapper,
            request_options=request_options,
        )

    async def put_enforced_guardrail_configuration(
        self,
        *,
        body: EnforcedGuardrailsConfigurationRequest | EnforcedGuardrailsConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PutEnforcedGuardrailConfigurationResponse, PutEnforcedGuardrailConfigurationErrorBody]:
        """Sets the account-level enforced guardrail configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/enforcedGuardrailsConfiguration"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EnforcedGuardrailsConfigurationRequest | EnforcedGuardrailsConfigurationRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[PutEnforcedGuardrailConfigurationResponse],
            error_mapper=put_enforced_guardrail_configuration_error_mapper,
            request_options=request_options,
        )
