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
from ..errors.complete_resource_token_auth_error import (
    CompleteResourceTokenAuthErrorBody,
    complete_resource_token_auth_error_mapper,
)
from ..errors.create_api_key_credential_provider_error import (
    CreateApiKeyCredentialProviderErrorBody,
    create_api_key_credential_provider_error_mapper,
)
from ..errors.create_consent_portal_error import CreateConsentPortalErrorBody, create_consent_portal_error_mapper
from ..errors.create_oauth2_credential_provider_error import (
    CreateOauth2CredentialProviderErrorBody,
    create_oauth2_credential_provider_error_mapper,
)
from ..errors.create_payment_credential_provider_error import (
    CreatePaymentCredentialProviderErrorBody,
    create_payment_credential_provider_error_mapper,
)
from ..errors.create_workload_identity_error import (
    CreateWorkloadIdentityErrorBody,
    create_workload_identity_error_mapper,
)
from ..errors.delete_api_key_credential_provider_error import (
    DeleteApiKeyCredentialProviderErrorBody,
    delete_api_key_credential_provider_error_mapper,
)
from ..errors.delete_consent_portal_error import DeleteConsentPortalErrorBody, delete_consent_portal_error_mapper
from ..errors.delete_oauth2_credential_provider_error import (
    DeleteOauth2CredentialProviderErrorBody,
    delete_oauth2_credential_provider_error_mapper,
)
from ..errors.delete_payment_credential_provider_error import (
    DeletePaymentCredentialProviderErrorBody,
    delete_payment_credential_provider_error_mapper,
)
from ..errors.delete_workload_identity_error import (
    DeleteWorkloadIdentityErrorBody,
    delete_workload_identity_error_mapper,
)
from ..errors.get_api_key_credential_provider_error import (
    GetApiKeyCredentialProviderErrorBody,
    get_api_key_credential_provider_error_mapper,
)
from ..errors.get_consent_portal_error import GetConsentPortalErrorBody, get_consent_portal_error_mapper
from ..errors.get_oauth2_credential_provider_error import (
    GetOauth2CredentialProviderErrorBody,
    get_oauth2_credential_provider_error_mapper,
)
from ..errors.get_payment_credential_provider_error import (
    GetPaymentCredentialProviderErrorBody,
    get_payment_credential_provider_error_mapper,
)
from ..errors.get_resource_api_key_error import GetResourceApiKeyErrorBody, get_resource_api_key_error_mapper
from ..errors.get_resource_oauth2_token_error import (
    GetResourceOauth2TokenErrorBody,
    get_resource_oauth2_token_error_mapper,
)
from ..errors.get_resource_payment_token_error import (
    GetResourcePaymentTokenErrorBody,
    get_resource_payment_token_error_mapper,
)
from ..errors.get_token_vault_error import GetTokenVaultErrorBody, get_token_vault_error_mapper
from ..errors.get_workload_access_token_error import (
    GetWorkloadAccessTokenErrorBody,
    get_workload_access_token_error_mapper,
)
from ..errors.get_workload_access_token_for_jwt_error import (
    GetWorkloadAccessTokenForJwtErrorBody,
    get_workload_access_token_for_jwt_error_mapper,
)
from ..errors.get_workload_access_token_for_user_id_error import (
    GetWorkloadAccessTokenForUserIdErrorBody,
    get_workload_access_token_for_user_id_error_mapper,
)
from ..errors.get_workload_identity_error import GetWorkloadIdentityErrorBody, get_workload_identity_error_mapper
from ..errors.list_api_key_credential_providers_error import (
    ListApiKeyCredentialProvidersErrorBody,
    list_api_key_credential_providers_error_mapper,
)
from ..errors.list_consent_portals_error import ListConsentPortalsErrorBody, list_consent_portals_error_mapper
from ..errors.list_oauth2_credential_providers_error import (
    ListOauth2CredentialProvidersErrorBody,
    list_oauth2_credential_providers_error_mapper,
)
from ..errors.list_payment_credential_providers_error import (
    ListPaymentCredentialProvidersErrorBody,
    list_payment_credential_providers_error_mapper,
)
from ..errors.list_workload_identities_error import (
    ListWorkloadIdentitiesErrorBody,
    list_workload_identities_error_mapper,
)
from ..errors.reset_token_vault_key_material_error import (
    ResetTokenVaultKeyMaterialErrorBody,
    reset_token_vault_key_material_error_mapper,
)
from ..errors.set_token_vault_cmk_error import SetTokenVaultCmkErrorBody, set_token_vault_cmk_error_mapper
from ..errors.update_api_key_credential_provider_error import (
    UpdateApiKeyCredentialProviderErrorBody,
    update_api_key_credential_provider_error_mapper,
)
from ..errors.update_consent_portal_error import UpdateConsentPortalErrorBody, update_consent_portal_error_mapper
from ..errors.update_oauth2_credential_provider_error import (
    UpdateOauth2CredentialProviderErrorBody,
    update_oauth2_credential_provider_error_mapper,
)
from ..errors.update_payment_credential_provider_error import (
    UpdatePaymentCredentialProviderErrorBody,
    update_payment_credential_provider_error_mapper,
)
from ..errors.update_workload_identity_error import (
    UpdateWorkloadIdentityErrorBody,
    update_workload_identity_error_mapper,
)
from ..models.create_api_key_credential_provider_response import CreateApiKeyCredentialProviderResponse
from ..models.create_consent_portal_response import CreateConsentPortalResponse
from ..models.create_oauth2_credential_provider_response import CreateOauth2CredentialProviderResponse
from ..models.create_payment_credential_provider_response import CreatePaymentCredentialProviderResponse
from ..models.create_workload_identity_response import CreateWorkloadIdentityResponse
from ..models.get_api_key_credential_provider_response import GetApiKeyCredentialProviderResponse
from ..models.get_consent_portal_response import GetConsentPortalResponse
from ..models.get_oauth2_credential_provider_response import GetOauth2CredentialProviderResponse
from ..models.get_payment_credential_provider_response import GetPaymentCredentialProviderResponse
from ..models.get_resource_api_key_response import GetResourceApiKeyResponse
from ..models.get_resource_oauth2_token_response import GetResourceOauth2TokenResponse
from ..models.get_resource_payment_token_response import GetResourcePaymentTokenResponse
from ..models.get_token_vault_response import GetTokenVaultResponse
from ..models.get_workload_access_token_for_jwt_response import GetWorkloadAccessTokenForJwtResponse
from ..models.get_workload_access_token_for_user_id_response import GetWorkloadAccessTokenForUserIdResponse
from ..models.get_workload_access_token_response import GetWorkloadAccessTokenResponse
from ..models.get_workload_identity_response import GetWorkloadIdentityResponse
from ..models.identities_api_key_request import IdentitiesApiKeyRequest, IdentitiesApiKeyRequestDict
from ..models.identities_complete_resource_token_auth_request import (
    IdentitiesCompleteResourceTokenAuthRequest,
    IdentitiesCompleteResourceTokenAuthRequestDict,
)
from ..models.identities_create_api_key_credential_provider_request import (
    IdentitiesCreateApiKeyCredentialProviderRequest,
    IdentitiesCreateApiKeyCredentialProviderRequestDict,
)
from ..models.identities_create_consent_portal_request import (
    IdentitiesCreateConsentPortalRequest,
    IdentitiesCreateConsentPortalRequestDict,
)
from ..models.identities_create_oauth2_credential_provider_request import (
    IdentitiesCreateOauth2CredentialProviderRequest,
    IdentitiesCreateOauth2CredentialProviderRequestDict,
)
from ..models.identities_create_payment_credential_provider_request import (
    IdentitiesCreatePaymentCredentialProviderRequest,
    IdentitiesCreatePaymentCredentialProviderRequestDict,
)
from ..models.identities_create_workload_identity_request import (
    IdentitiesCreateWorkloadIdentityRequest,
    IdentitiesCreateWorkloadIdentityRequestDict,
)
from ..models.identities_delete_api_key_credential_provider_request import (
    IdentitiesDeleteApiKeyCredentialProviderRequest,
    IdentitiesDeleteApiKeyCredentialProviderRequestDict,
)
from ..models.identities_delete_consent_portal_request import (
    IdentitiesDeleteConsentPortalRequest,
    IdentitiesDeleteConsentPortalRequestDict,
)
from ..models.identities_delete_oauth2_credential_provider_request import (
    IdentitiesDeleteOauth2CredentialProviderRequest,
    IdentitiesDeleteOauth2CredentialProviderRequestDict,
)
from ..models.identities_delete_payment_credential_provider_request import (
    IdentitiesDeletePaymentCredentialProviderRequest,
    IdentitiesDeletePaymentCredentialProviderRequestDict,
)
from ..models.identities_delete_workload_identity_request import (
    IdentitiesDeleteWorkloadIdentityRequest,
    IdentitiesDeleteWorkloadIdentityRequestDict,
)
from ..models.identities_get_api_key_credential_provider_request import (
    IdentitiesGetApiKeyCredentialProviderRequest,
    IdentitiesGetApiKeyCredentialProviderRequestDict,
)
from ..models.identities_get_consent_portal_request import (
    IdentitiesGetConsentPortalRequest,
    IdentitiesGetConsentPortalRequestDict,
)
from ..models.identities_get_oauth2_credential_provider_request import (
    IdentitiesGetOauth2CredentialProviderRequest,
    IdentitiesGetOauth2CredentialProviderRequestDict,
)
from ..models.identities_get_payment_credential_provider_request import (
    IdentitiesGetPaymentCredentialProviderRequest,
    IdentitiesGetPaymentCredentialProviderRequestDict,
)
from ..models.identities_get_token_vault_request import (
    IdentitiesGetTokenVaultRequest,
    IdentitiesGetTokenVaultRequestDict,
)
from ..models.identities_get_workload_access_token_for_jwt_request import (
    IdentitiesGetWorkloadAccessTokenForJwtRequest,
    IdentitiesGetWorkloadAccessTokenForJwtRequestDict,
)
from ..models.identities_get_workload_access_token_for_user_id_request import (
    IdentitiesGetWorkloadAccessTokenForUserIdRequest,
    IdentitiesGetWorkloadAccessTokenForUserIdRequestDict,
)
from ..models.identities_get_workload_access_token_request import (
    IdentitiesGetWorkloadAccessTokenRequest,
    IdentitiesGetWorkloadAccessTokenRequestDict,
)
from ..models.identities_get_workload_identity_request import (
    IdentitiesGetWorkloadIdentityRequest,
    IdentitiesGetWorkloadIdentityRequestDict,
)
from ..models.identities_list_api_key_credential_providers_request import (
    IdentitiesListApiKeyCredentialProvidersRequest,
    IdentitiesListApiKeyCredentialProvidersRequestDict,
)
from ..models.identities_list_consent_portals_request import (
    IdentitiesListConsentPortalsRequest,
    IdentitiesListConsentPortalsRequestDict,
)
from ..models.identities_list_oauth2_credential_providers_request import (
    IdentitiesListOauth2CredentialProvidersRequest,
    IdentitiesListOauth2CredentialProvidersRequestDict,
)
from ..models.identities_list_payment_credential_providers_request import (
    IdentitiesListPaymentCredentialProvidersRequest,
    IdentitiesListPaymentCredentialProvidersRequestDict,
)
from ..models.identities_list_workload_identities_request import (
    IdentitiesListWorkloadIdentitiesRequest,
    IdentitiesListWorkloadIdentitiesRequestDict,
)
from ..models.identities_oauth2_token_request import IdentitiesOauth2TokenRequest, IdentitiesOauth2TokenRequestDict
from ..models.identities_payment_token_request import IdentitiesPaymentTokenRequest, IdentitiesPaymentTokenRequestDict
from ..models.identities_reset_token_vault_key_material_request import (
    IdentitiesResetTokenVaultKeyMaterialRequest,
    IdentitiesResetTokenVaultKeyMaterialRequestDict,
)
from ..models.identities_set_token_vault_cmk_request import (
    IdentitiesSetTokenVaultCmkRequest,
    IdentitiesSetTokenVaultCmkRequestDict,
)
from ..models.identities_update_api_key_credential_provider_request import (
    IdentitiesUpdateApiKeyCredentialProviderRequest,
    IdentitiesUpdateApiKeyCredentialProviderRequestDict,
)
from ..models.identities_update_consent_portal_request import (
    IdentitiesUpdateConsentPortalRequest,
    IdentitiesUpdateConsentPortalRequestDict,
)
from ..models.identities_update_oauth2_credential_provider_request import (
    IdentitiesUpdateOauth2CredentialProviderRequest,
    IdentitiesUpdateOauth2CredentialProviderRequestDict,
)
from ..models.identities_update_payment_credential_provider_request import (
    IdentitiesUpdatePaymentCredentialProviderRequest,
    IdentitiesUpdatePaymentCredentialProviderRequestDict,
)
from ..models.identities_update_workload_identity_request import (
    IdentitiesUpdateWorkloadIdentityRequest,
    IdentitiesUpdateWorkloadIdentityRequestDict,
)
from ..models.list_api_key_credential_providers_response import ListApiKeyCredentialProvidersResponse
from ..models.list_consent_portals_response import ListConsentPortalsResponse
from ..models.list_oauth2_credential_providers_response import ListOauth2CredentialProvidersResponse
from ..models.list_payment_credential_providers_response import ListPaymentCredentialProvidersResponse
from ..models.list_workload_identities_response import ListWorkloadIdentitiesResponse
from ..models.reset_token_vault_key_material_response import ResetTokenVaultKeyMaterialResponse
from ..models.set_token_vault_cmk_response import SetTokenVaultCmkResponse
from ..models.update_api_key_credential_provider_response import UpdateApiKeyCredentialProviderResponse
from ..models.update_consent_portal_response import UpdateConsentPortalResponse
from ..models.update_oauth2_credential_provider_response import UpdateOauth2CredentialProviderResponse
from ..models.update_payment_credential_provider_response import UpdatePaymentCredentialProviderResponse
from ..models.update_workload_identity_response import UpdateWorkloadIdentityResponse
from ..server.server import Server


class Identities:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = IdentitiesWithRawResponse(client, server, auth)

    def complete_resource_token_auth(
        self,
        *,
        body: IdentitiesCompleteResourceTokenAuthRequest | IdentitiesCompleteResourceTokenAuthRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Confirms the user authentication session for obtaining OAuth2.0 tokens for a resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                UnauthorizedException ValidationException ``error`` is ``BedrockAgentcoreValidationException |
                UnauthorizedException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.complete_resource_token_auth(body=body, request_options=request_options))

    def create_api_key_credential_provider(
        self,
        *,
        body: (
            IdentitiesCreateApiKeyCredentialProviderRequest | IdentitiesCreateApiKeyCredentialProviderRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateApiKeyCredentialProviderResponse:
        """Creates a new API key credential provider.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException DecryptionFailure; EncryptionFailure;
                ResourceLimitExceededException; ValidationException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException UnauthorizedException ``error`` is ``DecryptionFailure
                | UnauthorizedException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.create_api_key_credential_provider(body=body, request_options=request_options)
        )

    def create_consent_portal(
        self,
        *,
        body: IdentitiesCreateConsentPortalRequest | IdentitiesCreateConsentPortalRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateConsentPortalResponse:
        """Creates a new consent portal.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException UnauthorizedException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | UnauthorizedException | ServiceQuotaExceededException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_consent_portal(body=body, request_options=request_options))

    def create_oauth2_credential_provider(
        self,
        *,
        body: (
            IdentitiesCreateOauth2CredentialProviderRequest | IdentitiesCreateOauth2CredentialProviderRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateOauth2CredentialProviderResponse:
        """Creates a new OAuth2 credential provider.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException DecryptionFailure; EncryptionFailure;
                ResourceLimitExceededException; ValidationException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException UnauthorizedException ``error`` is ``DecryptionFailure
                | UnauthorizedException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.create_oauth2_credential_provider(body=body, request_options=request_options)
        )

    def create_payment_credential_provider(
        self,
        *,
        body: (
            IdentitiesCreatePaymentCredentialProviderRequest
            | IdentitiesCreatePaymentCredentialProviderRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreatePaymentCredentialProviderResponse:
        """Creates a new payment credential provider for storing authentication credentials used by payment connectors
        to communicate with external payment providers.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException DecryptionFailure; EncryptionFailure;
                ResourceLimitExceededException; ValidationException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException UnauthorizedException ``error`` is ``DecryptionFailure
                | UnauthorizedException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.create_payment_credential_provider(body=body, request_options=request_options)
        )

    def create_workload_identity(
        self,
        *,
        body: IdentitiesCreateWorkloadIdentityRequest | IdentitiesCreateWorkloadIdentityRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateWorkloadIdentityResponse:
        """Creates a new workload identity.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException UnauthorizedException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | UnauthorizedException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.create_workload_identity(body=body, request_options=request_options))

    def delete_api_key_credential_provider(
        self,
        *,
        body: (
            IdentitiesDeleteApiKeyCredentialProviderRequest | IdentitiesDeleteApiKeyCredentialProviderRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes an API key credential provider.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                UnauthorizedException ValidationException ``error`` is ``BedrockAgentcoreControlValidationException |
                UnauthorizedException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_api_key_credential_provider(body=body, request_options=request_options)
        )

    def delete_consent_portal(
        self,
        *,
        body: IdentitiesDeleteConsentPortalRequest | IdentitiesDeleteConsentPortalRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a consent portal.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException UnauthorizedException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | UnauthorizedException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.delete_consent_portal(body=body, request_options=request_options))

    def delete_oauth2_credential_provider(
        self,
        *,
        body: (
            IdentitiesDeleteOauth2CredentialProviderRequest | IdentitiesDeleteOauth2CredentialProviderRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes an OAuth2 credential provider.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException UnauthorizedException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | UnauthorizedException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_oauth2_credential_provider(body=body, request_options=request_options)
        )

    def delete_payment_credential_provider(
        self,
        *,
        body: (
            IdentitiesDeletePaymentCredentialProviderRequest
            | IdentitiesDeletePaymentCredentialProviderRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a payment credential provider and its associated stored credentials.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                UnauthorizedException ValidationException ``error`` is ``BedrockAgentcoreControlValidationException |
                UnauthorizedException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_payment_credential_provider(body=body, request_options=request_options)
        )

    def delete_workload_identity(
        self,
        *,
        body: IdentitiesDeleteWorkloadIdentityRequest | IdentitiesDeleteWorkloadIdentityRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a workload identity.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                UnauthorizedException ValidationException ``error`` is ``BedrockAgentcoreControlValidationException |
                UnauthorizedException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_workload_identity(body=body, request_options=request_options))

    def get_api_key_credential_provider(
        self,
        *,
        body: (
            IdentitiesGetApiKeyCredentialProviderRequest | IdentitiesGetApiKeyCredentialProviderRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetApiKeyCredentialProviderResponse:
        """Retrieves information about an API key credential provider.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DecryptionFailure; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException UnauthorizedException ``error`` is ``DecryptionFailure |
                UnauthorizedException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_api_key_credential_provider(body=body, request_options=request_options)
        )

    def get_consent_portal(
        self,
        *,
        body: IdentitiesGetConsentPortalRequest | IdentitiesGetConsentPortalRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetConsentPortalResponse:
        """Retrieves information about a consent portal.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                UnauthorizedException ValidationException ``error`` is ``BedrockAgentcoreControlValidationException |
                UnauthorizedException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_consent_portal(body=body, request_options=request_options))

    def get_oauth2_credential_provider(
        self,
        *,
        body: (
            IdentitiesGetOauth2CredentialProviderRequest | IdentitiesGetOauth2CredentialProviderRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetOauth2CredentialProviderResponse:
        """Retrieves information about an OAuth2 credential provider.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DecryptionFailure; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException UnauthorizedException ``error`` is ``DecryptionFailure |
                UnauthorizedException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_oauth2_credential_provider(body=body, request_options=request_options)
        )

    def get_payment_credential_provider(
        self,
        *,
        body: (
            IdentitiesGetPaymentCredentialProviderRequest | IdentitiesGetPaymentCredentialProviderRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetPaymentCredentialProviderResponse:
        """Retrieves information about a specific payment credential provider.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DecryptionFailure; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException UnauthorizedException ``error`` is ``DecryptionFailure |
                UnauthorizedException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_payment_credential_provider(body=body, request_options=request_options)
        )

    def get_resource_api_key(
        self,
        *,
        body: IdentitiesApiKeyRequest | IdentitiesApiKeyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetResourceApiKeyResponse:
        """Retrieves the API key associated with an API key credential provider.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                UnauthorizedException ValidationException ``error`` is ``BedrockAgentcoreValidationException |
                UnauthorizedException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_resource_api_key(body=body, request_options=request_options))

    def get_resource_oauth2_token(
        self,
        *,
        body: IdentitiesOauth2TokenRequest | IdentitiesOauth2TokenRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetResourceOauth2TokenResponse:
        """Returns the OAuth 2.0 token of the provided resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                UnauthorizedException ValidationException ``error`` is ``BedrockAgentcoreValidationException |
                UnauthorizedException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_resource_oauth2_token(body=body, request_options=request_options))

    def get_resource_payment_token(
        self,
        *,
        body: IdentitiesPaymentTokenRequest | IdentitiesPaymentTokenRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetResourcePaymentTokenResponse:
        """Generates authentication tokens for payment providers that use vendor-specific authentication mechanisms.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                UnauthorizedException ValidationException ``error`` is ``BedrockAgentcoreValidationException |
                UnauthorizedException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_resource_payment_token(body=body, request_options=request_options))

    def get_token_vault(
        self,
        *,
        body: IdentitiesGetTokenVaultRequest | IdentitiesGetTokenVaultRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetTokenVaultResponse:
        """Retrieves information about a token vault.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                UnauthorizedException ValidationException ``error`` is ``BedrockAgentcoreControlValidationException |
                UnauthorizedException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_token_vault(body=body, request_options=request_options))

    def get_workload_access_token(
        self,
        *,
        body: IdentitiesGetWorkloadAccessTokenRequest | IdentitiesGetWorkloadAccessTokenRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetWorkloadAccessTokenResponse:
        """Obtains a workload access token for agentic workloads not acting on behalf of a user.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                UnauthorizedException ValidationException ``error`` is ``BedrockAgentcoreValidationException |
                UnauthorizedException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_workload_access_token(body=body, request_options=request_options))

    def get_workload_access_token_for_jwt(
        self,
        *,
        body: (
            IdentitiesGetWorkloadAccessTokenForJwtRequest | IdentitiesGetWorkloadAccessTokenForJwtRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetWorkloadAccessTokenForJwtResponse:
        """Obtains a workload access token for agentic workloads acting on behalf of a user, using a JWT token.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                UnauthorizedException ValidationException ``error`` is ``BedrockAgentcoreValidationException |
                UnauthorizedException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_workload_access_token_for_jwt(body=body, request_options=request_options)
        )

    def get_workload_access_token_for_user_id(
        self,
        *,
        body: (
            IdentitiesGetWorkloadAccessTokenForUserIdRequest
            | IdentitiesGetWorkloadAccessTokenForUserIdRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetWorkloadAccessTokenForUserIdResponse:
        """Obtains a workload access token for agentic workloads acting on behalf of a user, using the user's ID.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                UnauthorizedException ValidationException ``error`` is ``BedrockAgentcoreValidationException |
                UnauthorizedException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_workload_access_token_for_user_id(body=body, request_options=request_options)
        )

    def get_workload_identity(
        self,
        *,
        body: IdentitiesGetWorkloadIdentityRequest | IdentitiesGetWorkloadIdentityRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetWorkloadIdentityResponse:
        """Retrieves information about a workload identity.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                UnauthorizedException ValidationException ``error`` is ``BedrockAgentcoreControlValidationException |
                UnauthorizedException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_workload_identity(body=body, request_options=request_options))

    def list_api_key_credential_providers(
        self,
        *,
        body: (
            IdentitiesListApiKeyCredentialProvidersRequest | IdentitiesListApiKeyCredentialProvidersRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListApiKeyCredentialProvidersResponse:
        """Lists all API key credential providers in your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                UnauthorizedException ValidationException ``error`` is ``BedrockAgentcoreControlValidationException |
                UnauthorizedException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_api_key_credential_providers(body=body, request_options=request_options)
        )

    def list_consent_portals(
        self,
        *,
        body: IdentitiesListConsentPortalsRequest | IdentitiesListConsentPortalsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListConsentPortalsResponse:
        """Lists all of the consent portals in your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException UnauthorizedException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | UnauthorizedException |
                AccessDeniedException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.list_consent_portals(body=body, request_options=request_options))

    def list_oauth2_credential_providers(
        self,
        *,
        body: (
            IdentitiesListOauth2CredentialProvidersRequest | IdentitiesListOauth2CredentialProvidersRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListOauth2CredentialProvidersResponse:
        """Lists all OAuth2 credential providers in your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                UnauthorizedException ValidationException ``error`` is ``BedrockAgentcoreControlValidationException |
                UnauthorizedException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_oauth2_credential_providers(body=body, request_options=request_options)
        )

    def list_payment_credential_providers(
        self,
        *,
        body: (
            IdentitiesListPaymentCredentialProvidersRequest | IdentitiesListPaymentCredentialProvidersRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListPaymentCredentialProvidersResponse:
        """Lists all payment credential providers in the account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                UnauthorizedException ValidationException ``error`` is ``BedrockAgentcoreControlValidationException |
                UnauthorizedException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_payment_credential_providers(body=body, request_options=request_options)
        )

    def list_workload_identities(
        self,
        *,
        body: IdentitiesListWorkloadIdentitiesRequest | IdentitiesListWorkloadIdentitiesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListWorkloadIdentitiesResponse:
        """Lists all workload identities in your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                UnauthorizedException ValidationException ``error`` is ``BedrockAgentcoreControlValidationException |
                UnauthorizedException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.list_workload_identities(body=body, request_options=request_options))

    def reset_token_vault_key_material(
        self,
        *,
        body: (
            IdentitiesResetTokenVaultKeyMaterialRequest | IdentitiesResetTokenVaultKeyMaterialRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ResetTokenVaultKeyMaterialResponse:
        """Resets the key material for a token vault whose customer managed KMS key has been deleted, and re-encrypts
        the token vault with an Amazon Web Services managed key so that you can use the token vault again. This
        operation can't be undone. The reset permanently deletes the OAuth2 access tokens and refresh tokens stored in
        the token vault, including tokens obtained through all supported flows. After the reset, your agents must
        complete these flows again to get new tokens, and for user-delegated flows your users must authorize access
        again. The reset doesn't delete your credential providers or their configuration. You can reset a token vault
        only if its customer managed key has been deleted. If the key still exists, including when it's disabled or
        scheduled for deletion, this operation returns a ValidationException. To use the token vault again, enable the
        key or cancel its scheduled deletion in KMS. To switch to a different key, use SetTokenVaultCMK.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException UnauthorizedException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | UnauthorizedException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.reset_token_vault_key_material(body=body, request_options=request_options)
        )

    def set_token_vault_cmk(
        self,
        *,
        body: IdentitiesSetTokenVaultCmkRequest | IdentitiesSetTokenVaultCmkRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SetTokenVaultCmkResponse:
        """Sets the customer master key (CMK) for a token vault.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConcurrentModificationException; ConflictException InternalServerException
                ResourceNotFoundException ThrottlingException UnauthorizedException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | UnauthorizedException | AccessDeniedException |
                ResourceNotFoundException | ConcurrentModificationException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.set_token_vault_cmk(body=body, request_options=request_options))

    def update_api_key_credential_provider(
        self,
        *,
        body: (
            IdentitiesUpdateApiKeyCredentialProviderRequest | IdentitiesUpdateApiKeyCredentialProviderRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateApiKeyCredentialProviderResponse:
        """Updates an existing API key credential provider.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException DecryptionFailure; EncryptionFailure; ValidationException
                InternalServerException ResourceNotFoundException ServiceQuotaExceededException ThrottlingException
                UnauthorizedException ``error`` is ``DecryptionFailure | UnauthorizedException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.update_api_key_credential_provider(body=body, request_options=request_options)
        )

    def update_consent_portal(
        self,
        *,
        body: IdentitiesUpdateConsentPortalRequest | IdentitiesUpdateConsentPortalRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateConsentPortalResponse:
        """Updates an existing consent portal.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException UnauthorizedException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | UnauthorizedException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.update_consent_portal(body=body, request_options=request_options))

    def update_oauth2_credential_provider(
        self,
        *,
        body: (
            IdentitiesUpdateOauth2CredentialProviderRequest | IdentitiesUpdateOauth2CredentialProviderRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateOauth2CredentialProviderResponse:
        """Updates an existing OAuth2 credential provider.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException DecryptionFailure; EncryptionFailure; ValidationException
                InternalServerException ResourceNotFoundException ServiceQuotaExceededException ThrottlingException
                UnauthorizedException ``error`` is ``DecryptionFailure | UnauthorizedException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.update_oauth2_credential_provider(body=body, request_options=request_options)
        )

    def update_payment_credential_provider(
        self,
        *,
        body: (
            IdentitiesUpdatePaymentCredentialProviderRequest
            | IdentitiesUpdatePaymentCredentialProviderRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdatePaymentCredentialProviderResponse:
        """Updates an existing payment credential provider with new authentication credentials.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException DecryptionFailure; EncryptionFailure; ValidationException
                InternalServerException ResourceNotFoundException ServiceQuotaExceededException ThrottlingException
                UnauthorizedException ``error`` is ``DecryptionFailure | UnauthorizedException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.update_payment_credential_provider(body=body, request_options=request_options)
        )

    def update_workload_identity(
        self,
        *,
        body: IdentitiesUpdateWorkloadIdentityRequest | IdentitiesUpdateWorkloadIdentityRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateWorkloadIdentityResponse:
        """Updates an existing workload identity.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException UnauthorizedException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | UnauthorizedException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.update_workload_identity(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> IdentitiesWithRawResponse:
        return self._with_raw_response


class AsyncIdentities:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncIdentitiesWithRawResponse(client, server, auth)

    async def complete_resource_token_auth(
        self,
        *,
        body: IdentitiesCompleteResourceTokenAuthRequest | IdentitiesCompleteResourceTokenAuthRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Confirms the user authentication session for obtaining OAuth2.0 tokens for a resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                UnauthorizedException ValidationException ``error`` is ``BedrockAgentcoreValidationException |
                UnauthorizedException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.complete_resource_token_auth(body=body, request_options=request_options)
        )

    async def create_api_key_credential_provider(
        self,
        *,
        body: (
            IdentitiesCreateApiKeyCredentialProviderRequest | IdentitiesCreateApiKeyCredentialProviderRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateApiKeyCredentialProviderResponse:
        """Creates a new API key credential provider.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException DecryptionFailure; EncryptionFailure;
                ResourceLimitExceededException; ValidationException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException UnauthorizedException ``error`` is ``DecryptionFailure
                | UnauthorizedException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.create_api_key_credential_provider(body=body, request_options=request_options)
        )

    async def create_consent_portal(
        self,
        *,
        body: IdentitiesCreateConsentPortalRequest | IdentitiesCreateConsentPortalRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateConsentPortalResponse:
        """Creates a new consent portal.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException UnauthorizedException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | UnauthorizedException | ServiceQuotaExceededException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.create_consent_portal(body=body, request_options=request_options))

    async def create_oauth2_credential_provider(
        self,
        *,
        body: (
            IdentitiesCreateOauth2CredentialProviderRequest | IdentitiesCreateOauth2CredentialProviderRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateOauth2CredentialProviderResponse:
        """Creates a new OAuth2 credential provider.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException DecryptionFailure; EncryptionFailure;
                ResourceLimitExceededException; ValidationException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException UnauthorizedException ``error`` is ``DecryptionFailure
                | UnauthorizedException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.create_oauth2_credential_provider(body=body, request_options=request_options)
        )

    async def create_payment_credential_provider(
        self,
        *,
        body: (
            IdentitiesCreatePaymentCredentialProviderRequest
            | IdentitiesCreatePaymentCredentialProviderRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreatePaymentCredentialProviderResponse:
        """Creates a new payment credential provider for storing authentication credentials used by payment connectors
        to communicate with external payment providers.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException DecryptionFailure; EncryptionFailure;
                ResourceLimitExceededException; ValidationException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException UnauthorizedException ``error`` is ``DecryptionFailure
                | UnauthorizedException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.create_payment_credential_provider(body=body, request_options=request_options)
        )

    async def create_workload_identity(
        self,
        *,
        body: IdentitiesCreateWorkloadIdentityRequest | IdentitiesCreateWorkloadIdentityRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateWorkloadIdentityResponse:
        """Creates a new workload identity.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException UnauthorizedException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | UnauthorizedException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.create_workload_identity(body=body, request_options=request_options)
        )

    async def delete_api_key_credential_provider(
        self,
        *,
        body: (
            IdentitiesDeleteApiKeyCredentialProviderRequest | IdentitiesDeleteApiKeyCredentialProviderRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes an API key credential provider.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                UnauthorizedException ValidationException ``error`` is ``BedrockAgentcoreControlValidationException |
                UnauthorizedException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_api_key_credential_provider(body=body, request_options=request_options)
        )

    async def delete_consent_portal(
        self,
        *,
        body: IdentitiesDeleteConsentPortalRequest | IdentitiesDeleteConsentPortalRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a consent portal.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException UnauthorizedException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | UnauthorizedException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.delete_consent_portal(body=body, request_options=request_options))

    async def delete_oauth2_credential_provider(
        self,
        *,
        body: (
            IdentitiesDeleteOauth2CredentialProviderRequest | IdentitiesDeleteOauth2CredentialProviderRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes an OAuth2 credential provider.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException UnauthorizedException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | UnauthorizedException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_oauth2_credential_provider(body=body, request_options=request_options)
        )

    async def delete_payment_credential_provider(
        self,
        *,
        body: (
            IdentitiesDeletePaymentCredentialProviderRequest
            | IdentitiesDeletePaymentCredentialProviderRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a payment credential provider and its associated stored credentials.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                UnauthorizedException ValidationException ``error`` is ``BedrockAgentcoreControlValidationException |
                UnauthorizedException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_payment_credential_provider(body=body, request_options=request_options)
        )

    async def delete_workload_identity(
        self,
        *,
        body: IdentitiesDeleteWorkloadIdentityRequest | IdentitiesDeleteWorkloadIdentityRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a workload identity.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                UnauthorizedException ValidationException ``error`` is ``BedrockAgentcoreControlValidationException |
                UnauthorizedException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_workload_identity(body=body, request_options=request_options)
        )

    async def get_api_key_credential_provider(
        self,
        *,
        body: (
            IdentitiesGetApiKeyCredentialProviderRequest | IdentitiesGetApiKeyCredentialProviderRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetApiKeyCredentialProviderResponse:
        """Retrieves information about an API key credential provider.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DecryptionFailure; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException UnauthorizedException ``error`` is ``DecryptionFailure |
                UnauthorizedException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_api_key_credential_provider(body=body, request_options=request_options)
        )

    async def get_consent_portal(
        self,
        *,
        body: IdentitiesGetConsentPortalRequest | IdentitiesGetConsentPortalRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetConsentPortalResponse:
        """Retrieves information about a consent portal.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                UnauthorizedException ValidationException ``error`` is ``BedrockAgentcoreControlValidationException |
                UnauthorizedException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_consent_portal(body=body, request_options=request_options))

    async def get_oauth2_credential_provider(
        self,
        *,
        body: (
            IdentitiesGetOauth2CredentialProviderRequest | IdentitiesGetOauth2CredentialProviderRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetOauth2CredentialProviderResponse:
        """Retrieves information about an OAuth2 credential provider.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DecryptionFailure; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException UnauthorizedException ``error`` is ``DecryptionFailure |
                UnauthorizedException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_oauth2_credential_provider(body=body, request_options=request_options)
        )

    async def get_payment_credential_provider(
        self,
        *,
        body: (
            IdentitiesGetPaymentCredentialProviderRequest | IdentitiesGetPaymentCredentialProviderRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetPaymentCredentialProviderResponse:
        """Retrieves information about a specific payment credential provider.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DecryptionFailure; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException UnauthorizedException ``error`` is ``DecryptionFailure |
                UnauthorizedException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_payment_credential_provider(body=body, request_options=request_options)
        )

    async def get_resource_api_key(
        self,
        *,
        body: IdentitiesApiKeyRequest | IdentitiesApiKeyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetResourceApiKeyResponse:
        """Retrieves the API key associated with an API key credential provider.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                UnauthorizedException ValidationException ``error`` is ``BedrockAgentcoreValidationException |
                UnauthorizedException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_resource_api_key(body=body, request_options=request_options))

    async def get_resource_oauth2_token(
        self,
        *,
        body: IdentitiesOauth2TokenRequest | IdentitiesOauth2TokenRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetResourceOauth2TokenResponse:
        """Returns the OAuth 2.0 token of the provided resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                UnauthorizedException ValidationException ``error`` is ``BedrockAgentcoreValidationException |
                UnauthorizedException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_resource_oauth2_token(body=body, request_options=request_options)
        )

    async def get_resource_payment_token(
        self,
        *,
        body: IdentitiesPaymentTokenRequest | IdentitiesPaymentTokenRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetResourcePaymentTokenResponse:
        """Generates authentication tokens for payment providers that use vendor-specific authentication mechanisms.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                UnauthorizedException ValidationException ``error`` is ``BedrockAgentcoreValidationException |
                UnauthorizedException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_resource_payment_token(body=body, request_options=request_options)
        )

    async def get_token_vault(
        self,
        *,
        body: IdentitiesGetTokenVaultRequest | IdentitiesGetTokenVaultRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetTokenVaultResponse:
        """Retrieves information about a token vault.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                UnauthorizedException ValidationException ``error`` is ``BedrockAgentcoreControlValidationException |
                UnauthorizedException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_token_vault(body=body, request_options=request_options))

    async def get_workload_access_token(
        self,
        *,
        body: IdentitiesGetWorkloadAccessTokenRequest | IdentitiesGetWorkloadAccessTokenRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetWorkloadAccessTokenResponse:
        """Obtains a workload access token for agentic workloads not acting on behalf of a user.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                UnauthorizedException ValidationException ``error`` is ``BedrockAgentcoreValidationException |
                UnauthorizedException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_workload_access_token(body=body, request_options=request_options)
        )

    async def get_workload_access_token_for_jwt(
        self,
        *,
        body: (
            IdentitiesGetWorkloadAccessTokenForJwtRequest | IdentitiesGetWorkloadAccessTokenForJwtRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetWorkloadAccessTokenForJwtResponse:
        """Obtains a workload access token for agentic workloads acting on behalf of a user, using a JWT token.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                UnauthorizedException ValidationException ``error`` is ``BedrockAgentcoreValidationException |
                UnauthorizedException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_workload_access_token_for_jwt(body=body, request_options=request_options)
        )

    async def get_workload_access_token_for_user_id(
        self,
        *,
        body: (
            IdentitiesGetWorkloadAccessTokenForUserIdRequest
            | IdentitiesGetWorkloadAccessTokenForUserIdRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetWorkloadAccessTokenForUserIdResponse:
        """Obtains a workload access token for agentic workloads acting on behalf of a user, using the user's ID.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                UnauthorizedException ValidationException ``error`` is ``BedrockAgentcoreValidationException |
                UnauthorizedException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_workload_access_token_for_user_id(
                body=body, request_options=request_options
            ),
        )

    async def get_workload_identity(
        self,
        *,
        body: IdentitiesGetWorkloadIdentityRequest | IdentitiesGetWorkloadIdentityRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetWorkloadIdentityResponse:
        """Retrieves information about a workload identity.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                UnauthorizedException ValidationException ``error`` is ``BedrockAgentcoreControlValidationException |
                UnauthorizedException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_workload_identity(body=body, request_options=request_options))

    async def list_api_key_credential_providers(
        self,
        *,
        body: (
            IdentitiesListApiKeyCredentialProvidersRequest | IdentitiesListApiKeyCredentialProvidersRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListApiKeyCredentialProvidersResponse:
        """Lists all API key credential providers in your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                UnauthorizedException ValidationException ``error`` is ``BedrockAgentcoreControlValidationException |
                UnauthorizedException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_api_key_credential_providers(body=body, request_options=request_options)
        )

    async def list_consent_portals(
        self,
        *,
        body: IdentitiesListConsentPortalsRequest | IdentitiesListConsentPortalsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListConsentPortalsResponse:
        """Lists all of the consent portals in your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException UnauthorizedException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | UnauthorizedException |
                AccessDeniedException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.list_consent_portals(body=body, request_options=request_options))

    async def list_oauth2_credential_providers(
        self,
        *,
        body: (
            IdentitiesListOauth2CredentialProvidersRequest | IdentitiesListOauth2CredentialProvidersRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListOauth2CredentialProvidersResponse:
        """Lists all OAuth2 credential providers in your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                UnauthorizedException ValidationException ``error`` is ``BedrockAgentcoreControlValidationException |
                UnauthorizedException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_oauth2_credential_providers(body=body, request_options=request_options)
        )

    async def list_payment_credential_providers(
        self,
        *,
        body: (
            IdentitiesListPaymentCredentialProvidersRequest | IdentitiesListPaymentCredentialProvidersRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListPaymentCredentialProvidersResponse:
        """Lists all payment credential providers in the account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                UnauthorizedException ValidationException ``error`` is ``BedrockAgentcoreControlValidationException |
                UnauthorizedException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_payment_credential_providers(body=body, request_options=request_options)
        )

    async def list_workload_identities(
        self,
        *,
        body: IdentitiesListWorkloadIdentitiesRequest | IdentitiesListWorkloadIdentitiesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListWorkloadIdentitiesResponse:
        """Lists all workload identities in your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                UnauthorizedException ValidationException ``error`` is ``BedrockAgentcoreControlValidationException |
                UnauthorizedException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_workload_identities(body=body, request_options=request_options)
        )

    async def reset_token_vault_key_material(
        self,
        *,
        body: (
            IdentitiesResetTokenVaultKeyMaterialRequest | IdentitiesResetTokenVaultKeyMaterialRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ResetTokenVaultKeyMaterialResponse:
        """Resets the key material for a token vault whose customer managed KMS key has been deleted, and re-encrypts
        the token vault with an Amazon Web Services managed key so that you can use the token vault again. This
        operation can't be undone. The reset permanently deletes the OAuth2 access tokens and refresh tokens stored in
        the token vault, including tokens obtained through all supported flows. After the reset, your agents must
        complete these flows again to get new tokens, and for user-delegated flows your users must authorize access
        again. The reset doesn't delete your credential providers or their configuration. You can reset a token vault
        only if its customer managed key has been deleted. If the key still exists, including when it's disabled or
        scheduled for deletion, this operation returns a ValidationException. To use the token vault again, enable the
        key or cancel its scheduled deletion in KMS. To switch to a different key, use SetTokenVaultCMK.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException UnauthorizedException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | UnauthorizedException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.reset_token_vault_key_material(body=body, request_options=request_options)
        )

    async def set_token_vault_cmk(
        self,
        *,
        body: IdentitiesSetTokenVaultCmkRequest | IdentitiesSetTokenVaultCmkRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SetTokenVaultCmkResponse:
        """Sets the customer master key (CMK) for a token vault.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConcurrentModificationException; ConflictException InternalServerException
                ResourceNotFoundException ThrottlingException UnauthorizedException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | UnauthorizedException | AccessDeniedException |
                ResourceNotFoundException | ConcurrentModificationException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.set_token_vault_cmk(body=body, request_options=request_options))

    async def update_api_key_credential_provider(
        self,
        *,
        body: (
            IdentitiesUpdateApiKeyCredentialProviderRequest | IdentitiesUpdateApiKeyCredentialProviderRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateApiKeyCredentialProviderResponse:
        """Updates an existing API key credential provider.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException DecryptionFailure; EncryptionFailure; ValidationException
                InternalServerException ResourceNotFoundException ServiceQuotaExceededException ThrottlingException
                UnauthorizedException ``error`` is ``DecryptionFailure | UnauthorizedException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_api_key_credential_provider(body=body, request_options=request_options)
        )

    async def update_consent_portal(
        self,
        *,
        body: IdentitiesUpdateConsentPortalRequest | IdentitiesUpdateConsentPortalRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateConsentPortalResponse:
        """Updates an existing consent portal.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException UnauthorizedException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | UnauthorizedException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.update_consent_portal(body=body, request_options=request_options))

    async def update_oauth2_credential_provider(
        self,
        *,
        body: (
            IdentitiesUpdateOauth2CredentialProviderRequest | IdentitiesUpdateOauth2CredentialProviderRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateOauth2CredentialProviderResponse:
        """Updates an existing OAuth2 credential provider.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException DecryptionFailure; EncryptionFailure; ValidationException
                InternalServerException ResourceNotFoundException ServiceQuotaExceededException ThrottlingException
                UnauthorizedException ``error`` is ``DecryptionFailure | UnauthorizedException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_oauth2_credential_provider(body=body, request_options=request_options)
        )

    async def update_payment_credential_provider(
        self,
        *,
        body: (
            IdentitiesUpdatePaymentCredentialProviderRequest
            | IdentitiesUpdatePaymentCredentialProviderRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdatePaymentCredentialProviderResponse:
        """Updates an existing payment credential provider with new authentication credentials.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException DecryptionFailure; EncryptionFailure; ValidationException
                InternalServerException ResourceNotFoundException ServiceQuotaExceededException ThrottlingException
                UnauthorizedException ``error`` is ``DecryptionFailure | UnauthorizedException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_payment_credential_provider(body=body, request_options=request_options)
        )

    async def update_workload_identity(
        self,
        *,
        body: IdentitiesUpdateWorkloadIdentityRequest | IdentitiesUpdateWorkloadIdentityRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateWorkloadIdentityResponse:
        """Updates an existing workload identity.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException UnauthorizedException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | UnauthorizedException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.update_workload_identity(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncIdentitiesWithRawResponse:
        return self._with_raw_response


class IdentitiesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def complete_resource_token_auth(
        self,
        *,
        body: IdentitiesCompleteResourceTokenAuthRequest | IdentitiesCompleteResourceTokenAuthRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], CompleteResourceTokenAuthErrorBody]:
        """Confirms the user authentication session for obtaining OAuth2.0 tokens for a resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/identities/CompleteResourceTokenAuth"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                IdentitiesCompleteResourceTokenAuthRequest | IdentitiesCompleteResourceTokenAuthRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=complete_resource_token_auth_error_mapper,
            request_options=request_options,
        )

    def create_api_key_credential_provider(
        self,
        *,
        body: (
            IdentitiesCreateApiKeyCredentialProviderRequest | IdentitiesCreateApiKeyCredentialProviderRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateApiKeyCredentialProviderResponse, CreateApiKeyCredentialProviderErrorBody]:
        """Creates a new API key credential provider.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/identities/CreateApiKeyCredentialProvider"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    IdentitiesCreateApiKeyCredentialProviderRequest
                    | IdentitiesCreateApiKeyCredentialProviderRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateApiKeyCredentialProviderResponse],
            error_mapper=create_api_key_credential_provider_error_mapper,
            request_options=request_options,
        )

    def create_consent_portal(
        self,
        *,
        body: IdentitiesCreateConsentPortalRequest | IdentitiesCreateConsentPortalRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateConsentPortalResponse, CreateConsentPortalErrorBody]:
        """Creates a new consent portal.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/identities/CreateConsentPortal"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[IdentitiesCreateConsentPortalRequest | IdentitiesCreateConsentPortalRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateConsentPortalResponse],
            error_mapper=create_consent_portal_error_mapper,
            request_options=request_options,
        )

    def create_oauth2_credential_provider(
        self,
        *,
        body: (
            IdentitiesCreateOauth2CredentialProviderRequest | IdentitiesCreateOauth2CredentialProviderRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateOauth2CredentialProviderResponse, CreateOauth2CredentialProviderErrorBody]:
        """Creates a new OAuth2 credential provider.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/identities/CreateOauth2CredentialProvider"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    IdentitiesCreateOauth2CredentialProviderRequest
                    | IdentitiesCreateOauth2CredentialProviderRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateOauth2CredentialProviderResponse],
            error_mapper=create_oauth2_credential_provider_error_mapper,
            request_options=request_options,
        )

    def create_payment_credential_provider(
        self,
        *,
        body: (
            IdentitiesCreatePaymentCredentialProviderRequest
            | IdentitiesCreatePaymentCredentialProviderRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePaymentCredentialProviderResponse, CreatePaymentCredentialProviderErrorBody]:
        """Creates a new payment credential provider for storing authentication credentials used by payment connectors
        to communicate with external payment providers.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/identities/CreatePaymentCredentialProvider"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    IdentitiesCreatePaymentCredentialProviderRequest
                    | IdentitiesCreatePaymentCredentialProviderRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreatePaymentCredentialProviderResponse],
            error_mapper=create_payment_credential_provider_error_mapper,
            request_options=request_options,
        )

    def create_workload_identity(
        self,
        *,
        body: IdentitiesCreateWorkloadIdentityRequest | IdentitiesCreateWorkloadIdentityRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateWorkloadIdentityResponse, CreateWorkloadIdentityErrorBody]:
        """Creates a new workload identity.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/identities/CreateWorkloadIdentity"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                IdentitiesCreateWorkloadIdentityRequest | IdentitiesCreateWorkloadIdentityRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateWorkloadIdentityResponse],
            error_mapper=create_workload_identity_error_mapper,
            request_options=request_options,
        )

    def delete_api_key_credential_provider(
        self,
        *,
        body: (
            IdentitiesDeleteApiKeyCredentialProviderRequest | IdentitiesDeleteApiKeyCredentialProviderRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteApiKeyCredentialProviderErrorBody]:
        """Deletes an API key credential provider.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/identities/DeleteApiKeyCredentialProvider"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    IdentitiesDeleteApiKeyCredentialProviderRequest
                    | IdentitiesDeleteApiKeyCredentialProviderRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_api_key_credential_provider_error_mapper,
            request_options=request_options,
        )

    def delete_consent_portal(
        self,
        *,
        body: IdentitiesDeleteConsentPortalRequest | IdentitiesDeleteConsentPortalRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteConsentPortalErrorBody]:
        """Deletes a consent portal.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/identities/DeleteConsentPortal"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[IdentitiesDeleteConsentPortalRequest | IdentitiesDeleteConsentPortalRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_consent_portal_error_mapper,
            request_options=request_options,
        )

    def delete_oauth2_credential_provider(
        self,
        *,
        body: (
            IdentitiesDeleteOauth2CredentialProviderRequest | IdentitiesDeleteOauth2CredentialProviderRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteOauth2CredentialProviderErrorBody]:
        """Deletes an OAuth2 credential provider.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/identities/DeleteOauth2CredentialProvider"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    IdentitiesDeleteOauth2CredentialProviderRequest
                    | IdentitiesDeleteOauth2CredentialProviderRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_oauth2_credential_provider_error_mapper,
            request_options=request_options,
        )

    def delete_payment_credential_provider(
        self,
        *,
        body: (
            IdentitiesDeletePaymentCredentialProviderRequest
            | IdentitiesDeletePaymentCredentialProviderRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeletePaymentCredentialProviderErrorBody]:
        """Deletes a payment credential provider and its associated stored credentials.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/identities/DeletePaymentCredentialProvider"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    IdentitiesDeletePaymentCredentialProviderRequest
                    | IdentitiesDeletePaymentCredentialProviderRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_payment_credential_provider_error_mapper,
            request_options=request_options,
        )

    def delete_workload_identity(
        self,
        *,
        body: IdentitiesDeleteWorkloadIdentityRequest | IdentitiesDeleteWorkloadIdentityRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteWorkloadIdentityErrorBody]:
        """Deletes a workload identity.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/identities/DeleteWorkloadIdentity"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                IdentitiesDeleteWorkloadIdentityRequest | IdentitiesDeleteWorkloadIdentityRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_workload_identity_error_mapper,
            request_options=request_options,
        )

    def get_api_key_credential_provider(
        self,
        *,
        body: (
            IdentitiesGetApiKeyCredentialProviderRequest | IdentitiesGetApiKeyCredentialProviderRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetApiKeyCredentialProviderResponse, GetApiKeyCredentialProviderErrorBody]:
        """Retrieves information about an API key credential provider.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/identities/GetApiKeyCredentialProvider"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                IdentitiesGetApiKeyCredentialProviderRequest | IdentitiesGetApiKeyCredentialProviderRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetApiKeyCredentialProviderResponse],
            error_mapper=get_api_key_credential_provider_error_mapper,
            request_options=request_options,
        )

    def get_consent_portal(
        self,
        *,
        body: IdentitiesGetConsentPortalRequest | IdentitiesGetConsentPortalRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetConsentPortalResponse, GetConsentPortalErrorBody]:
        """Retrieves information about a consent portal.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/identities/GetConsentPortal"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[IdentitiesGetConsentPortalRequest | IdentitiesGetConsentPortalRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetConsentPortalResponse],
            error_mapper=get_consent_portal_error_mapper,
            request_options=request_options,
        )

    def get_oauth2_credential_provider(
        self,
        *,
        body: (
            IdentitiesGetOauth2CredentialProviderRequest | IdentitiesGetOauth2CredentialProviderRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetOauth2CredentialProviderResponse, GetOauth2CredentialProviderErrorBody]:
        """Retrieves information about an OAuth2 credential provider.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/identities/GetOauth2CredentialProvider"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                IdentitiesGetOauth2CredentialProviderRequest | IdentitiesGetOauth2CredentialProviderRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetOauth2CredentialProviderResponse],
            error_mapper=get_oauth2_credential_provider_error_mapper,
            request_options=request_options,
        )

    def get_payment_credential_provider(
        self,
        *,
        body: (
            IdentitiesGetPaymentCredentialProviderRequest | IdentitiesGetPaymentCredentialProviderRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetPaymentCredentialProviderResponse, GetPaymentCredentialProviderErrorBody]:
        """Retrieves information about a specific payment credential provider.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/identities/GetPaymentCredentialProvider"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                IdentitiesGetPaymentCredentialProviderRequest | IdentitiesGetPaymentCredentialProviderRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetPaymentCredentialProviderResponse],
            error_mapper=get_payment_credential_provider_error_mapper,
            request_options=request_options,
        )

    def get_resource_api_key(
        self,
        *,
        body: IdentitiesApiKeyRequest | IdentitiesApiKeyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetResourceApiKeyResponse, GetResourceApiKeyErrorBody]:
        """Retrieves the API key associated with an API key credential provider.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/identities/api-key"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[IdentitiesApiKeyRequest | IdentitiesApiKeyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetResourceApiKeyResponse],
            error_mapper=get_resource_api_key_error_mapper,
            request_options=request_options,
        )

    def get_resource_oauth2_token(
        self,
        *,
        body: IdentitiesOauth2TokenRequest | IdentitiesOauth2TokenRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetResourceOauth2TokenResponse, GetResourceOauth2TokenErrorBody]:
        """Returns the OAuth 2.0 token of the provided resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/identities/oauth2/token"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[IdentitiesOauth2TokenRequest | IdentitiesOauth2TokenRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetResourceOauth2TokenResponse],
            error_mapper=get_resource_oauth2_token_error_mapper,
            request_options=request_options,
        )

    def get_resource_payment_token(
        self,
        *,
        body: IdentitiesPaymentTokenRequest | IdentitiesPaymentTokenRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetResourcePaymentTokenResponse, GetResourcePaymentTokenErrorBody]:
        """Generates authentication tokens for payment providers that use vendor-specific authentication mechanisms.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/identities/payment/token"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[IdentitiesPaymentTokenRequest | IdentitiesPaymentTokenRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetResourcePaymentTokenResponse],
            error_mapper=get_resource_payment_token_error_mapper,
            request_options=request_options,
        )

    def get_token_vault(
        self,
        *,
        body: IdentitiesGetTokenVaultRequest | IdentitiesGetTokenVaultRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetTokenVaultResponse, GetTokenVaultErrorBody]:
        """Retrieves information about a token vault.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/identities/get-token-vault"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[IdentitiesGetTokenVaultRequest | IdentitiesGetTokenVaultRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetTokenVaultResponse],
            error_mapper=get_token_vault_error_mapper,
            request_options=request_options,
        )

    def get_workload_access_token(
        self,
        *,
        body: IdentitiesGetWorkloadAccessTokenRequest | IdentitiesGetWorkloadAccessTokenRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetWorkloadAccessTokenResponse, GetWorkloadAccessTokenErrorBody]:
        """Obtains a workload access token for agentic workloads not acting on behalf of a user.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/identities/GetWorkloadAccessToken"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                IdentitiesGetWorkloadAccessTokenRequest | IdentitiesGetWorkloadAccessTokenRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetWorkloadAccessTokenResponse],
            error_mapper=get_workload_access_token_error_mapper,
            request_options=request_options,
        )

    def get_workload_access_token_for_jwt(
        self,
        *,
        body: (
            IdentitiesGetWorkloadAccessTokenForJwtRequest | IdentitiesGetWorkloadAccessTokenForJwtRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetWorkloadAccessTokenForJwtResponse, GetWorkloadAccessTokenForJwtErrorBody]:
        """Obtains a workload access token for agentic workloads acting on behalf of a user, using a JWT token.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/identities/GetWorkloadAccessTokenForJWT"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                IdentitiesGetWorkloadAccessTokenForJwtRequest | IdentitiesGetWorkloadAccessTokenForJwtRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetWorkloadAccessTokenForJwtResponse],
            error_mapper=get_workload_access_token_for_jwt_error_mapper,
            request_options=request_options,
        )

    def get_workload_access_token_for_user_id(
        self,
        *,
        body: (
            IdentitiesGetWorkloadAccessTokenForUserIdRequest
            | IdentitiesGetWorkloadAccessTokenForUserIdRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetWorkloadAccessTokenForUserIdResponse, GetWorkloadAccessTokenForUserIdErrorBody]:
        """Obtains a workload access token for agentic workloads acting on behalf of a user, using the user's ID.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/identities/GetWorkloadAccessTokenForUserId"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    IdentitiesGetWorkloadAccessTokenForUserIdRequest
                    | IdentitiesGetWorkloadAccessTokenForUserIdRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetWorkloadAccessTokenForUserIdResponse],
            error_mapper=get_workload_access_token_for_user_id_error_mapper,
            request_options=request_options,
        )

    def get_workload_identity(
        self,
        *,
        body: IdentitiesGetWorkloadIdentityRequest | IdentitiesGetWorkloadIdentityRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetWorkloadIdentityResponse, GetWorkloadIdentityErrorBody]:
        """Retrieves information about a workload identity.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/identities/GetWorkloadIdentity"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[IdentitiesGetWorkloadIdentityRequest | IdentitiesGetWorkloadIdentityRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetWorkloadIdentityResponse],
            error_mapper=get_workload_identity_error_mapper,
            request_options=request_options,
        )

    def list_api_key_credential_providers(
        self,
        *,
        body: (
            IdentitiesListApiKeyCredentialProvidersRequest | IdentitiesListApiKeyCredentialProvidersRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListApiKeyCredentialProvidersResponse, ListApiKeyCredentialProvidersErrorBody]:
        """Lists all API key credential providers in your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/identities/ListApiKeyCredentialProviders"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    IdentitiesListApiKeyCredentialProvidersRequest
                    | IdentitiesListApiKeyCredentialProvidersRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListApiKeyCredentialProvidersResponse],
            error_mapper=list_api_key_credential_providers_error_mapper,
            request_options=request_options,
        )

    def list_consent_portals(
        self,
        *,
        body: IdentitiesListConsentPortalsRequest | IdentitiesListConsentPortalsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListConsentPortalsResponse, ListConsentPortalsErrorBody]:
        """Lists all of the consent portals in your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/identities/ListConsentPortals"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[IdentitiesListConsentPortalsRequest | IdentitiesListConsentPortalsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListConsentPortalsResponse],
            error_mapper=list_consent_portals_error_mapper,
            request_options=request_options,
        )

    def list_oauth2_credential_providers(
        self,
        *,
        body: (
            IdentitiesListOauth2CredentialProvidersRequest | IdentitiesListOauth2CredentialProvidersRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListOauth2CredentialProvidersResponse, ListOauth2CredentialProvidersErrorBody]:
        """Lists all OAuth2 credential providers in your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/identities/ListOauth2CredentialProviders"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    IdentitiesListOauth2CredentialProvidersRequest
                    | IdentitiesListOauth2CredentialProvidersRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListOauth2CredentialProvidersResponse],
            error_mapper=list_oauth2_credential_providers_error_mapper,
            request_options=request_options,
        )

    def list_payment_credential_providers(
        self,
        *,
        body: (
            IdentitiesListPaymentCredentialProvidersRequest | IdentitiesListPaymentCredentialProvidersRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPaymentCredentialProvidersResponse, ListPaymentCredentialProvidersErrorBody]:
        """Lists all payment credential providers in the account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/identities/ListPaymentCredentialProviders"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    IdentitiesListPaymentCredentialProvidersRequest
                    | IdentitiesListPaymentCredentialProvidersRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListPaymentCredentialProvidersResponse],
            error_mapper=list_payment_credential_providers_error_mapper,
            request_options=request_options,
        )

    def list_workload_identities(
        self,
        *,
        body: IdentitiesListWorkloadIdentitiesRequest | IdentitiesListWorkloadIdentitiesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListWorkloadIdentitiesResponse, ListWorkloadIdentitiesErrorBody]:
        """Lists all workload identities in your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/identities/ListWorkloadIdentities"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                IdentitiesListWorkloadIdentitiesRequest | IdentitiesListWorkloadIdentitiesRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListWorkloadIdentitiesResponse],
            error_mapper=list_workload_identities_error_mapper,
            request_options=request_options,
        )

    def reset_token_vault_key_material(
        self,
        *,
        body: (
            IdentitiesResetTokenVaultKeyMaterialRequest | IdentitiesResetTokenVaultKeyMaterialRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ResetTokenVaultKeyMaterialResponse, ResetTokenVaultKeyMaterialErrorBody]:
        """Resets the key material for a token vault whose customer managed KMS key has been deleted, and re-encrypts
        the token vault with an Amazon Web Services managed key so that you can use the token vault again. This
        operation can't be undone. The reset permanently deletes the OAuth2 access tokens and refresh tokens stored in
        the token vault, including tokens obtained through all supported flows. After the reset, your agents must
        complete these flows again to get new tokens, and for user-delegated flows your users must authorize access
        again. The reset doesn't delete your credential providers or their configuration. You can reset a token vault
        only if its customer managed key has been deleted. If the key still exists, including when it's disabled or
        scheduled for deletion, this operation returns a ValidationException. To use the token vault again, enable the
        key or cancel its scheduled deletion in KMS. To switch to a different key, use SetTokenVaultCMK.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/identities/reset-token-vault-key-material"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                IdentitiesResetTokenVaultKeyMaterialRequest | IdentitiesResetTokenVaultKeyMaterialRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ResetTokenVaultKeyMaterialResponse],
            error_mapper=reset_token_vault_key_material_error_mapper,
            request_options=request_options,
        )

    def set_token_vault_cmk(
        self,
        *,
        body: IdentitiesSetTokenVaultCmkRequest | IdentitiesSetTokenVaultCmkRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SetTokenVaultCmkResponse, SetTokenVaultCmkErrorBody]:
        """Sets the customer master key (CMK) for a token vault.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/identities/set-token-vault-cmk"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[IdentitiesSetTokenVaultCmkRequest | IdentitiesSetTokenVaultCmkRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SetTokenVaultCmkResponse],
            error_mapper=set_token_vault_cmk_error_mapper,
            request_options=request_options,
        )

    def update_api_key_credential_provider(
        self,
        *,
        body: (
            IdentitiesUpdateApiKeyCredentialProviderRequest | IdentitiesUpdateApiKeyCredentialProviderRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateApiKeyCredentialProviderResponse, UpdateApiKeyCredentialProviderErrorBody]:
        """Updates an existing API key credential provider.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/identities/UpdateApiKeyCredentialProvider"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    IdentitiesUpdateApiKeyCredentialProviderRequest
                    | IdentitiesUpdateApiKeyCredentialProviderRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateApiKeyCredentialProviderResponse],
            error_mapper=update_api_key_credential_provider_error_mapper,
            request_options=request_options,
        )

    def update_consent_portal(
        self,
        *,
        body: IdentitiesUpdateConsentPortalRequest | IdentitiesUpdateConsentPortalRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateConsentPortalResponse, UpdateConsentPortalErrorBody]:
        """Updates an existing consent portal.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/identities/UpdateConsentPortal"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[IdentitiesUpdateConsentPortalRequest | IdentitiesUpdateConsentPortalRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateConsentPortalResponse],
            error_mapper=update_consent_portal_error_mapper,
            request_options=request_options,
        )

    def update_oauth2_credential_provider(
        self,
        *,
        body: (
            IdentitiesUpdateOauth2CredentialProviderRequest | IdentitiesUpdateOauth2CredentialProviderRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateOauth2CredentialProviderResponse, UpdateOauth2CredentialProviderErrorBody]:
        """Updates an existing OAuth2 credential provider.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/identities/UpdateOauth2CredentialProvider"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    IdentitiesUpdateOauth2CredentialProviderRequest
                    | IdentitiesUpdateOauth2CredentialProviderRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateOauth2CredentialProviderResponse],
            error_mapper=update_oauth2_credential_provider_error_mapper,
            request_options=request_options,
        )

    def update_payment_credential_provider(
        self,
        *,
        body: (
            IdentitiesUpdatePaymentCredentialProviderRequest
            | IdentitiesUpdatePaymentCredentialProviderRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdatePaymentCredentialProviderResponse, UpdatePaymentCredentialProviderErrorBody]:
        """Updates an existing payment credential provider with new authentication credentials.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/identities/UpdatePaymentCredentialProvider"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    IdentitiesUpdatePaymentCredentialProviderRequest
                    | IdentitiesUpdatePaymentCredentialProviderRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdatePaymentCredentialProviderResponse],
            error_mapper=update_payment_credential_provider_error_mapper,
            request_options=request_options,
        )

    def update_workload_identity(
        self,
        *,
        body: IdentitiesUpdateWorkloadIdentityRequest | IdentitiesUpdateWorkloadIdentityRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateWorkloadIdentityResponse, UpdateWorkloadIdentityErrorBody]:
        """Updates an existing workload identity.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/identities/UpdateWorkloadIdentity"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                IdentitiesUpdateWorkloadIdentityRequest | IdentitiesUpdateWorkloadIdentityRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateWorkloadIdentityResponse],
            error_mapper=update_workload_identity_error_mapper,
            request_options=request_options,
        )


class AsyncIdentitiesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def complete_resource_token_auth(
        self,
        *,
        body: IdentitiesCompleteResourceTokenAuthRequest | IdentitiesCompleteResourceTokenAuthRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], CompleteResourceTokenAuthErrorBody]:
        """Confirms the user authentication session for obtaining OAuth2.0 tokens for a resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/identities/CompleteResourceTokenAuth"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                IdentitiesCompleteResourceTokenAuthRequest | IdentitiesCompleteResourceTokenAuthRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=complete_resource_token_auth_error_mapper,
            request_options=request_options,
        )

    async def create_api_key_credential_provider(
        self,
        *,
        body: (
            IdentitiesCreateApiKeyCredentialProviderRequest | IdentitiesCreateApiKeyCredentialProviderRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateApiKeyCredentialProviderResponse, CreateApiKeyCredentialProviderErrorBody]:
        """Creates a new API key credential provider.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/identities/CreateApiKeyCredentialProvider"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    IdentitiesCreateApiKeyCredentialProviderRequest
                    | IdentitiesCreateApiKeyCredentialProviderRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateApiKeyCredentialProviderResponse],
            error_mapper=create_api_key_credential_provider_error_mapper,
            request_options=request_options,
        )

    async def create_consent_portal(
        self,
        *,
        body: IdentitiesCreateConsentPortalRequest | IdentitiesCreateConsentPortalRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateConsentPortalResponse, CreateConsentPortalErrorBody]:
        """Creates a new consent portal.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/identities/CreateConsentPortal"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[IdentitiesCreateConsentPortalRequest | IdentitiesCreateConsentPortalRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateConsentPortalResponse],
            error_mapper=create_consent_portal_error_mapper,
            request_options=request_options,
        )

    async def create_oauth2_credential_provider(
        self,
        *,
        body: (
            IdentitiesCreateOauth2CredentialProviderRequest | IdentitiesCreateOauth2CredentialProviderRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateOauth2CredentialProviderResponse, CreateOauth2CredentialProviderErrorBody]:
        """Creates a new OAuth2 credential provider.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/identities/CreateOauth2CredentialProvider"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    IdentitiesCreateOauth2CredentialProviderRequest
                    | IdentitiesCreateOauth2CredentialProviderRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateOauth2CredentialProviderResponse],
            error_mapper=create_oauth2_credential_provider_error_mapper,
            request_options=request_options,
        )

    async def create_payment_credential_provider(
        self,
        *,
        body: (
            IdentitiesCreatePaymentCredentialProviderRequest
            | IdentitiesCreatePaymentCredentialProviderRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePaymentCredentialProviderResponse, CreatePaymentCredentialProviderErrorBody]:
        """Creates a new payment credential provider for storing authentication credentials used by payment connectors
        to communicate with external payment providers.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/identities/CreatePaymentCredentialProvider"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    IdentitiesCreatePaymentCredentialProviderRequest
                    | IdentitiesCreatePaymentCredentialProviderRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreatePaymentCredentialProviderResponse],
            error_mapper=create_payment_credential_provider_error_mapper,
            request_options=request_options,
        )

    async def create_workload_identity(
        self,
        *,
        body: IdentitiesCreateWorkloadIdentityRequest | IdentitiesCreateWorkloadIdentityRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateWorkloadIdentityResponse, CreateWorkloadIdentityErrorBody]:
        """Creates a new workload identity.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/identities/CreateWorkloadIdentity"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                IdentitiesCreateWorkloadIdentityRequest | IdentitiesCreateWorkloadIdentityRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateWorkloadIdentityResponse],
            error_mapper=create_workload_identity_error_mapper,
            request_options=request_options,
        )

    async def delete_api_key_credential_provider(
        self,
        *,
        body: (
            IdentitiesDeleteApiKeyCredentialProviderRequest | IdentitiesDeleteApiKeyCredentialProviderRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteApiKeyCredentialProviderErrorBody]:
        """Deletes an API key credential provider.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/identities/DeleteApiKeyCredentialProvider"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    IdentitiesDeleteApiKeyCredentialProviderRequest
                    | IdentitiesDeleteApiKeyCredentialProviderRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_api_key_credential_provider_error_mapper,
            request_options=request_options,
        )

    async def delete_consent_portal(
        self,
        *,
        body: IdentitiesDeleteConsentPortalRequest | IdentitiesDeleteConsentPortalRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteConsentPortalErrorBody]:
        """Deletes a consent portal.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/identities/DeleteConsentPortal"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[IdentitiesDeleteConsentPortalRequest | IdentitiesDeleteConsentPortalRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_consent_portal_error_mapper,
            request_options=request_options,
        )

    async def delete_oauth2_credential_provider(
        self,
        *,
        body: (
            IdentitiesDeleteOauth2CredentialProviderRequest | IdentitiesDeleteOauth2CredentialProviderRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteOauth2CredentialProviderErrorBody]:
        """Deletes an OAuth2 credential provider.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/identities/DeleteOauth2CredentialProvider"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    IdentitiesDeleteOauth2CredentialProviderRequest
                    | IdentitiesDeleteOauth2CredentialProviderRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_oauth2_credential_provider_error_mapper,
            request_options=request_options,
        )

    async def delete_payment_credential_provider(
        self,
        *,
        body: (
            IdentitiesDeletePaymentCredentialProviderRequest
            | IdentitiesDeletePaymentCredentialProviderRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeletePaymentCredentialProviderErrorBody]:
        """Deletes a payment credential provider and its associated stored credentials.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/identities/DeletePaymentCredentialProvider"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    IdentitiesDeletePaymentCredentialProviderRequest
                    | IdentitiesDeletePaymentCredentialProviderRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_payment_credential_provider_error_mapper,
            request_options=request_options,
        )

    async def delete_workload_identity(
        self,
        *,
        body: IdentitiesDeleteWorkloadIdentityRequest | IdentitiesDeleteWorkloadIdentityRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteWorkloadIdentityErrorBody]:
        """Deletes a workload identity.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/identities/DeleteWorkloadIdentity"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                IdentitiesDeleteWorkloadIdentityRequest | IdentitiesDeleteWorkloadIdentityRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_workload_identity_error_mapper,
            request_options=request_options,
        )

    async def get_api_key_credential_provider(
        self,
        *,
        body: (
            IdentitiesGetApiKeyCredentialProviderRequest | IdentitiesGetApiKeyCredentialProviderRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetApiKeyCredentialProviderResponse, GetApiKeyCredentialProviderErrorBody]:
        """Retrieves information about an API key credential provider.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/identities/GetApiKeyCredentialProvider"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                IdentitiesGetApiKeyCredentialProviderRequest | IdentitiesGetApiKeyCredentialProviderRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetApiKeyCredentialProviderResponse],
            error_mapper=get_api_key_credential_provider_error_mapper,
            request_options=request_options,
        )

    async def get_consent_portal(
        self,
        *,
        body: IdentitiesGetConsentPortalRequest | IdentitiesGetConsentPortalRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetConsentPortalResponse, GetConsentPortalErrorBody]:
        """Retrieves information about a consent portal.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/identities/GetConsentPortal"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[IdentitiesGetConsentPortalRequest | IdentitiesGetConsentPortalRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetConsentPortalResponse],
            error_mapper=get_consent_portal_error_mapper,
            request_options=request_options,
        )

    async def get_oauth2_credential_provider(
        self,
        *,
        body: (
            IdentitiesGetOauth2CredentialProviderRequest | IdentitiesGetOauth2CredentialProviderRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetOauth2CredentialProviderResponse, GetOauth2CredentialProviderErrorBody]:
        """Retrieves information about an OAuth2 credential provider.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/identities/GetOauth2CredentialProvider"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                IdentitiesGetOauth2CredentialProviderRequest | IdentitiesGetOauth2CredentialProviderRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetOauth2CredentialProviderResponse],
            error_mapper=get_oauth2_credential_provider_error_mapper,
            request_options=request_options,
        )

    async def get_payment_credential_provider(
        self,
        *,
        body: (
            IdentitiesGetPaymentCredentialProviderRequest | IdentitiesGetPaymentCredentialProviderRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetPaymentCredentialProviderResponse, GetPaymentCredentialProviderErrorBody]:
        """Retrieves information about a specific payment credential provider.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/identities/GetPaymentCredentialProvider"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                IdentitiesGetPaymentCredentialProviderRequest | IdentitiesGetPaymentCredentialProviderRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetPaymentCredentialProviderResponse],
            error_mapper=get_payment_credential_provider_error_mapper,
            request_options=request_options,
        )

    async def get_resource_api_key(
        self,
        *,
        body: IdentitiesApiKeyRequest | IdentitiesApiKeyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetResourceApiKeyResponse, GetResourceApiKeyErrorBody]:
        """Retrieves the API key associated with an API key credential provider.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/identities/api-key"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[IdentitiesApiKeyRequest | IdentitiesApiKeyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetResourceApiKeyResponse],
            error_mapper=get_resource_api_key_error_mapper,
            request_options=request_options,
        )

    async def get_resource_oauth2_token(
        self,
        *,
        body: IdentitiesOauth2TokenRequest | IdentitiesOauth2TokenRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetResourceOauth2TokenResponse, GetResourceOauth2TokenErrorBody]:
        """Returns the OAuth 2.0 token of the provided resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/identities/oauth2/token"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[IdentitiesOauth2TokenRequest | IdentitiesOauth2TokenRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetResourceOauth2TokenResponse],
            error_mapper=get_resource_oauth2_token_error_mapper,
            request_options=request_options,
        )

    async def get_resource_payment_token(
        self,
        *,
        body: IdentitiesPaymentTokenRequest | IdentitiesPaymentTokenRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetResourcePaymentTokenResponse, GetResourcePaymentTokenErrorBody]:
        """Generates authentication tokens for payment providers that use vendor-specific authentication mechanisms.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/identities/payment/token"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[IdentitiesPaymentTokenRequest | IdentitiesPaymentTokenRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetResourcePaymentTokenResponse],
            error_mapper=get_resource_payment_token_error_mapper,
            request_options=request_options,
        )

    async def get_token_vault(
        self,
        *,
        body: IdentitiesGetTokenVaultRequest | IdentitiesGetTokenVaultRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetTokenVaultResponse, GetTokenVaultErrorBody]:
        """Retrieves information about a token vault.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/identities/get-token-vault"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[IdentitiesGetTokenVaultRequest | IdentitiesGetTokenVaultRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetTokenVaultResponse],
            error_mapper=get_token_vault_error_mapper,
            request_options=request_options,
        )

    async def get_workload_access_token(
        self,
        *,
        body: IdentitiesGetWorkloadAccessTokenRequest | IdentitiesGetWorkloadAccessTokenRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetWorkloadAccessTokenResponse, GetWorkloadAccessTokenErrorBody]:
        """Obtains a workload access token for agentic workloads not acting on behalf of a user.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/identities/GetWorkloadAccessToken"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                IdentitiesGetWorkloadAccessTokenRequest | IdentitiesGetWorkloadAccessTokenRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetWorkloadAccessTokenResponse],
            error_mapper=get_workload_access_token_error_mapper,
            request_options=request_options,
        )

    async def get_workload_access_token_for_jwt(
        self,
        *,
        body: (
            IdentitiesGetWorkloadAccessTokenForJwtRequest | IdentitiesGetWorkloadAccessTokenForJwtRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetWorkloadAccessTokenForJwtResponse, GetWorkloadAccessTokenForJwtErrorBody]:
        """Obtains a workload access token for agentic workloads acting on behalf of a user, using a JWT token.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/identities/GetWorkloadAccessTokenForJWT"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                IdentitiesGetWorkloadAccessTokenForJwtRequest | IdentitiesGetWorkloadAccessTokenForJwtRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetWorkloadAccessTokenForJwtResponse],
            error_mapper=get_workload_access_token_for_jwt_error_mapper,
            request_options=request_options,
        )

    async def get_workload_access_token_for_user_id(
        self,
        *,
        body: (
            IdentitiesGetWorkloadAccessTokenForUserIdRequest
            | IdentitiesGetWorkloadAccessTokenForUserIdRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetWorkloadAccessTokenForUserIdResponse, GetWorkloadAccessTokenForUserIdErrorBody]:
        """Obtains a workload access token for agentic workloads acting on behalf of a user, using the user's ID.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/identities/GetWorkloadAccessTokenForUserId"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    IdentitiesGetWorkloadAccessTokenForUserIdRequest
                    | IdentitiesGetWorkloadAccessTokenForUserIdRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetWorkloadAccessTokenForUserIdResponse],
            error_mapper=get_workload_access_token_for_user_id_error_mapper,
            request_options=request_options,
        )

    async def get_workload_identity(
        self,
        *,
        body: IdentitiesGetWorkloadIdentityRequest | IdentitiesGetWorkloadIdentityRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetWorkloadIdentityResponse, GetWorkloadIdentityErrorBody]:
        """Retrieves information about a workload identity.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/identities/GetWorkloadIdentity"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[IdentitiesGetWorkloadIdentityRequest | IdentitiesGetWorkloadIdentityRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetWorkloadIdentityResponse],
            error_mapper=get_workload_identity_error_mapper,
            request_options=request_options,
        )

    async def list_api_key_credential_providers(
        self,
        *,
        body: (
            IdentitiesListApiKeyCredentialProvidersRequest | IdentitiesListApiKeyCredentialProvidersRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListApiKeyCredentialProvidersResponse, ListApiKeyCredentialProvidersErrorBody]:
        """Lists all API key credential providers in your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/identities/ListApiKeyCredentialProviders"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    IdentitiesListApiKeyCredentialProvidersRequest
                    | IdentitiesListApiKeyCredentialProvidersRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListApiKeyCredentialProvidersResponse],
            error_mapper=list_api_key_credential_providers_error_mapper,
            request_options=request_options,
        )

    async def list_consent_portals(
        self,
        *,
        body: IdentitiesListConsentPortalsRequest | IdentitiesListConsentPortalsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListConsentPortalsResponse, ListConsentPortalsErrorBody]:
        """Lists all of the consent portals in your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/identities/ListConsentPortals"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[IdentitiesListConsentPortalsRequest | IdentitiesListConsentPortalsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListConsentPortalsResponse],
            error_mapper=list_consent_portals_error_mapper,
            request_options=request_options,
        )

    async def list_oauth2_credential_providers(
        self,
        *,
        body: (
            IdentitiesListOauth2CredentialProvidersRequest | IdentitiesListOauth2CredentialProvidersRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListOauth2CredentialProvidersResponse, ListOauth2CredentialProvidersErrorBody]:
        """Lists all OAuth2 credential providers in your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/identities/ListOauth2CredentialProviders"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    IdentitiesListOauth2CredentialProvidersRequest
                    | IdentitiesListOauth2CredentialProvidersRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListOauth2CredentialProvidersResponse],
            error_mapper=list_oauth2_credential_providers_error_mapper,
            request_options=request_options,
        )

    async def list_payment_credential_providers(
        self,
        *,
        body: (
            IdentitiesListPaymentCredentialProvidersRequest | IdentitiesListPaymentCredentialProvidersRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPaymentCredentialProvidersResponse, ListPaymentCredentialProvidersErrorBody]:
        """Lists all payment credential providers in the account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/identities/ListPaymentCredentialProviders"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    IdentitiesListPaymentCredentialProvidersRequest
                    | IdentitiesListPaymentCredentialProvidersRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListPaymentCredentialProvidersResponse],
            error_mapper=list_payment_credential_providers_error_mapper,
            request_options=request_options,
        )

    async def list_workload_identities(
        self,
        *,
        body: IdentitiesListWorkloadIdentitiesRequest | IdentitiesListWorkloadIdentitiesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListWorkloadIdentitiesResponse, ListWorkloadIdentitiesErrorBody]:
        """Lists all workload identities in your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/identities/ListWorkloadIdentities"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                IdentitiesListWorkloadIdentitiesRequest | IdentitiesListWorkloadIdentitiesRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListWorkloadIdentitiesResponse],
            error_mapper=list_workload_identities_error_mapper,
            request_options=request_options,
        )

    async def reset_token_vault_key_material(
        self,
        *,
        body: (
            IdentitiesResetTokenVaultKeyMaterialRequest | IdentitiesResetTokenVaultKeyMaterialRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ResetTokenVaultKeyMaterialResponse, ResetTokenVaultKeyMaterialErrorBody]:
        """Resets the key material for a token vault whose customer managed KMS key has been deleted, and re-encrypts
        the token vault with an Amazon Web Services managed key so that you can use the token vault again. This
        operation can't be undone. The reset permanently deletes the OAuth2 access tokens and refresh tokens stored in
        the token vault, including tokens obtained through all supported flows. After the reset, your agents must
        complete these flows again to get new tokens, and for user-delegated flows your users must authorize access
        again. The reset doesn't delete your credential providers or their configuration. You can reset a token vault
        only if its customer managed key has been deleted. If the key still exists, including when it's disabled or
        scheduled for deletion, this operation returns a ValidationException. To use the token vault again, enable the
        key or cancel its scheduled deletion in KMS. To switch to a different key, use SetTokenVaultCMK.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/identities/reset-token-vault-key-material"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                IdentitiesResetTokenVaultKeyMaterialRequest | IdentitiesResetTokenVaultKeyMaterialRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ResetTokenVaultKeyMaterialResponse],
            error_mapper=reset_token_vault_key_material_error_mapper,
            request_options=request_options,
        )

    async def set_token_vault_cmk(
        self,
        *,
        body: IdentitiesSetTokenVaultCmkRequest | IdentitiesSetTokenVaultCmkRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SetTokenVaultCmkResponse, SetTokenVaultCmkErrorBody]:
        """Sets the customer master key (CMK) for a token vault.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/identities/set-token-vault-cmk"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[IdentitiesSetTokenVaultCmkRequest | IdentitiesSetTokenVaultCmkRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SetTokenVaultCmkResponse],
            error_mapper=set_token_vault_cmk_error_mapper,
            request_options=request_options,
        )

    async def update_api_key_credential_provider(
        self,
        *,
        body: (
            IdentitiesUpdateApiKeyCredentialProviderRequest | IdentitiesUpdateApiKeyCredentialProviderRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateApiKeyCredentialProviderResponse, UpdateApiKeyCredentialProviderErrorBody]:
        """Updates an existing API key credential provider.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/identities/UpdateApiKeyCredentialProvider"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    IdentitiesUpdateApiKeyCredentialProviderRequest
                    | IdentitiesUpdateApiKeyCredentialProviderRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateApiKeyCredentialProviderResponse],
            error_mapper=update_api_key_credential_provider_error_mapper,
            request_options=request_options,
        )

    async def update_consent_portal(
        self,
        *,
        body: IdentitiesUpdateConsentPortalRequest | IdentitiesUpdateConsentPortalRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateConsentPortalResponse, UpdateConsentPortalErrorBody]:
        """Updates an existing consent portal.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/identities/UpdateConsentPortal"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[IdentitiesUpdateConsentPortalRequest | IdentitiesUpdateConsentPortalRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateConsentPortalResponse],
            error_mapper=update_consent_portal_error_mapper,
            request_options=request_options,
        )

    async def update_oauth2_credential_provider(
        self,
        *,
        body: (
            IdentitiesUpdateOauth2CredentialProviderRequest | IdentitiesUpdateOauth2CredentialProviderRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateOauth2CredentialProviderResponse, UpdateOauth2CredentialProviderErrorBody]:
        """Updates an existing OAuth2 credential provider.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/identities/UpdateOauth2CredentialProvider"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    IdentitiesUpdateOauth2CredentialProviderRequest
                    | IdentitiesUpdateOauth2CredentialProviderRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateOauth2CredentialProviderResponse],
            error_mapper=update_oauth2_credential_provider_error_mapper,
            request_options=request_options,
        )

    async def update_payment_credential_provider(
        self,
        *,
        body: (
            IdentitiesUpdatePaymentCredentialProviderRequest
            | IdentitiesUpdatePaymentCredentialProviderRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdatePaymentCredentialProviderResponse, UpdatePaymentCredentialProviderErrorBody]:
        """Updates an existing payment credential provider with new authentication credentials.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/identities/UpdatePaymentCredentialProvider"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    IdentitiesUpdatePaymentCredentialProviderRequest
                    | IdentitiesUpdatePaymentCredentialProviderRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdatePaymentCredentialProviderResponse],
            error_mapper=update_payment_credential_provider_error_mapper,
            request_options=request_options,
        )

    async def update_workload_identity(
        self,
        *,
        body: IdentitiesUpdateWorkloadIdentityRequest | IdentitiesUpdateWorkloadIdentityRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateWorkloadIdentityResponse, UpdateWorkloadIdentityErrorBody]:
        """Updates an existing workload identity.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/identities/UpdateWorkloadIdentity"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                IdentitiesUpdateWorkloadIdentityRequest | IdentitiesUpdateWorkloadIdentityRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateWorkloadIdentityResponse],
            error_mapper=update_workload_identity_error_mapper,
            request_options=request_options,
        )
