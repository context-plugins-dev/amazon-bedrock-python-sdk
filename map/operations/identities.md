<!-- Generated file — do not edit; regenerated with the SDK. -->

# Identities — operations

Accessor: `client.identities` · Source: `amazon_bedrock/apis/identities.py` · 35 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.identities.complete_resource_token_auth

- **Route**: `POST /identities/CompleteResourceTokenAuth`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def complete_resource_token_auth(*, body: IdentitiesCompleteResourceTokenAuthRequest | IdentitiesCompleteResourceTokenAuthRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], CompleteResourceTokenAuthErrorBody]`
- **Error**: `CompleteResourceTokenAuthErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IdentitiesCompleteResourceTokenAuthRequest` | `amazon_bedrock/models/identities_complete_resource_token_auth_request.py` |
| `IdentitiesCompleteResourceTokenAuthRequestDict` | `amazon_bedrock/models/identities_complete_resource_token_auth_request.py` |
| `CompleteResourceTokenAuthErrorBody` | `amazon_bedrock/errors/complete_resource_token_auth_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `UnauthorizedException` | `amazon_bedrock/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.identities.create_api_key_credential_provider

- **Route**: `POST /identities/CreateApiKeyCredentialProvider`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def create_api_key_credential_provider(*, body: IdentitiesCreateApiKeyCredentialProviderRequest | IdentitiesCreateApiKeyCredentialProviderRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateApiKeyCredentialProviderResponse`
- **Returns (raw)**: `ApiResult[CreateApiKeyCredentialProviderResponse, CreateApiKeyCredentialProviderErrorBody]`
- **Error**: `CreateApiKeyCredentialProviderErrorBody` — **Case A (typed)**
- **Error arms**: `DecryptionFailure` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IdentitiesCreateApiKeyCredentialProviderRequest` | `amazon_bedrock/models/identities_create_api_key_credential_provider_request.py` |
| `IdentitiesCreateApiKeyCredentialProviderRequestDict` | `amazon_bedrock/models/identities_create_api_key_credential_provider_request.py` |
| `CreateApiKeyCredentialProviderResponse` | `amazon_bedrock/models/create_api_key_credential_provider_response.py` |
| `CreateApiKeyCredentialProviderErrorBody` | `amazon_bedrock/errors/create_api_key_credential_provider_error.py` |
| `DecryptionFailure` | `amazon_bedrock/models/decryption_failure.py` |
| `UnauthorizedException` | `amazon_bedrock/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.identities.create_consent_portal

- **Route**: `POST /identities/CreateConsentPortal`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def create_consent_portal(*, body: IdentitiesCreateConsentPortalRequest | IdentitiesCreateConsentPortalRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateConsentPortalResponse`
- **Returns (raw)**: `ApiResult[CreateConsentPortalResponse, CreateConsentPortalErrorBody]`
- **Error**: `CreateConsentPortalErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IdentitiesCreateConsentPortalRequest` | `amazon_bedrock/models/identities_create_consent_portal_request.py` |
| `IdentitiesCreateConsentPortalRequestDict` | `amazon_bedrock/models/identities_create_consent_portal_request.py` |
| `CreateConsentPortalResponse` | `amazon_bedrock/models/create_consent_portal_response.py` |
| `CreateConsentPortalErrorBody` | `amazon_bedrock/errors/create_consent_portal_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `UnauthorizedException` | `amazon_bedrock/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.identities.create_oauth2_credential_provider

- **Route**: `POST /identities/CreateOauth2CredentialProvider`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def create_oauth2_credential_provider(*, body: IdentitiesCreateOauth2CredentialProviderRequest | IdentitiesCreateOauth2CredentialProviderRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateOauth2CredentialProviderResponse`
- **Returns (raw)**: `ApiResult[CreateOauth2CredentialProviderResponse, CreateOauth2CredentialProviderErrorBody]`
- **Error**: `CreateOauth2CredentialProviderErrorBody` — **Case A (typed)**
- **Error arms**: `DecryptionFailure` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IdentitiesCreateOauth2CredentialProviderRequest` | `amazon_bedrock/models/identities_create_oauth2_credential_provider_request.py` |
| `IdentitiesCreateOauth2CredentialProviderRequestDict` | `amazon_bedrock/models/identities_create_oauth2_credential_provider_request.py` |
| `CreateOauth2CredentialProviderResponse` | `amazon_bedrock/models/create_oauth2_credential_provider_response.py` |
| `CreateOauth2CredentialProviderErrorBody` | `amazon_bedrock/errors/create_oauth2_credential_provider_error.py` |
| `DecryptionFailure` | `amazon_bedrock/models/decryption_failure.py` |
| `UnauthorizedException` | `amazon_bedrock/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.identities.create_payment_credential_provider

- **Route**: `POST /identities/CreatePaymentCredentialProvider`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def create_payment_credential_provider(*, body: IdentitiesCreatePaymentCredentialProviderRequest | IdentitiesCreatePaymentCredentialProviderRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreatePaymentCredentialProviderResponse`
- **Returns (raw)**: `ApiResult[CreatePaymentCredentialProviderResponse, CreatePaymentCredentialProviderErrorBody]`
- **Error**: `CreatePaymentCredentialProviderErrorBody` — **Case A (typed)**
- **Error arms**: `DecryptionFailure` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IdentitiesCreatePaymentCredentialProviderRequest` | `amazon_bedrock/models/identities_create_payment_credential_provider_request.py` |
| `IdentitiesCreatePaymentCredentialProviderRequestDict` | `amazon_bedrock/models/identities_create_payment_credential_provider_request.py` |
| `CreatePaymentCredentialProviderResponse` | `amazon_bedrock/models/create_payment_credential_provider_response.py` |
| `CreatePaymentCredentialProviderErrorBody` | `amazon_bedrock/errors/create_payment_credential_provider_error.py` |
| `DecryptionFailure` | `amazon_bedrock/models/decryption_failure.py` |
| `UnauthorizedException` | `amazon_bedrock/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.identities.create_workload_identity

- **Route**: `POST /identities/CreateWorkloadIdentity`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def create_workload_identity(*, body: IdentitiesCreateWorkloadIdentityRequest | IdentitiesCreateWorkloadIdentityRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateWorkloadIdentityResponse`
- **Returns (raw)**: `ApiResult[CreateWorkloadIdentityResponse, CreateWorkloadIdentityErrorBody]`
- **Error**: `CreateWorkloadIdentityErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IdentitiesCreateWorkloadIdentityRequest` | `amazon_bedrock/models/identities_create_workload_identity_request.py` |
| `IdentitiesCreateWorkloadIdentityRequestDict` | `amazon_bedrock/models/identities_create_workload_identity_request.py` |
| `CreateWorkloadIdentityResponse` | `amazon_bedrock/models/create_workload_identity_response.py` |
| `CreateWorkloadIdentityErrorBody` | `amazon_bedrock/errors/create_workload_identity_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `UnauthorizedException` | `amazon_bedrock/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.identities.delete_api_key_credential_provider

- **Route**: `POST /identities/DeleteApiKeyCredentialProvider`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def delete_api_key_credential_provider(*, body: IdentitiesDeleteApiKeyCredentialProviderRequest | IdentitiesDeleteApiKeyCredentialProviderRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteApiKeyCredentialProviderErrorBody]`
- **Error**: `DeleteApiKeyCredentialProviderErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IdentitiesDeleteApiKeyCredentialProviderRequest` | `amazon_bedrock/models/identities_delete_api_key_credential_provider_request.py` |
| `IdentitiesDeleteApiKeyCredentialProviderRequestDict` | `amazon_bedrock/models/identities_delete_api_key_credential_provider_request.py` |
| `DeleteApiKeyCredentialProviderErrorBody` | `amazon_bedrock/errors/delete_api_key_credential_provider_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `UnauthorizedException` | `amazon_bedrock/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.identities.delete_consent_portal

- **Route**: `POST /identities/DeleteConsentPortal`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def delete_consent_portal(*, body: IdentitiesDeleteConsentPortalRequest | IdentitiesDeleteConsentPortalRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteConsentPortalErrorBody]`
- **Error**: `DeleteConsentPortalErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IdentitiesDeleteConsentPortalRequest` | `amazon_bedrock/models/identities_delete_consent_portal_request.py` |
| `IdentitiesDeleteConsentPortalRequestDict` | `amazon_bedrock/models/identities_delete_consent_portal_request.py` |
| `DeleteConsentPortalErrorBody` | `amazon_bedrock/errors/delete_consent_portal_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `UnauthorizedException` | `amazon_bedrock/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.identities.delete_oauth2_credential_provider

- **Route**: `POST /identities/DeleteOauth2CredentialProvider`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def delete_oauth2_credential_provider(*, body: IdentitiesDeleteOauth2CredentialProviderRequest | IdentitiesDeleteOauth2CredentialProviderRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteOauth2CredentialProviderErrorBody]`
- **Error**: `DeleteOauth2CredentialProviderErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IdentitiesDeleteOauth2CredentialProviderRequest` | `amazon_bedrock/models/identities_delete_oauth2_credential_provider_request.py` |
| `IdentitiesDeleteOauth2CredentialProviderRequestDict` | `amazon_bedrock/models/identities_delete_oauth2_credential_provider_request.py` |
| `DeleteOauth2CredentialProviderErrorBody` | `amazon_bedrock/errors/delete_oauth2_credential_provider_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `UnauthorizedException` | `amazon_bedrock/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.identities.delete_payment_credential_provider

- **Route**: `POST /identities/DeletePaymentCredentialProvider`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def delete_payment_credential_provider(*, body: IdentitiesDeletePaymentCredentialProviderRequest | IdentitiesDeletePaymentCredentialProviderRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeletePaymentCredentialProviderErrorBody]`
- **Error**: `DeletePaymentCredentialProviderErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IdentitiesDeletePaymentCredentialProviderRequest` | `amazon_bedrock/models/identities_delete_payment_credential_provider_request.py` |
| `IdentitiesDeletePaymentCredentialProviderRequestDict` | `amazon_bedrock/models/identities_delete_payment_credential_provider_request.py` |
| `DeletePaymentCredentialProviderErrorBody` | `amazon_bedrock/errors/delete_payment_credential_provider_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `UnauthorizedException` | `amazon_bedrock/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.identities.delete_workload_identity

- **Route**: `POST /identities/DeleteWorkloadIdentity`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def delete_workload_identity(*, body: IdentitiesDeleteWorkloadIdentityRequest | IdentitiesDeleteWorkloadIdentityRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteWorkloadIdentityErrorBody]`
- **Error**: `DeleteWorkloadIdentityErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IdentitiesDeleteWorkloadIdentityRequest` | `amazon_bedrock/models/identities_delete_workload_identity_request.py` |
| `IdentitiesDeleteWorkloadIdentityRequestDict` | `amazon_bedrock/models/identities_delete_workload_identity_request.py` |
| `DeleteWorkloadIdentityErrorBody` | `amazon_bedrock/errors/delete_workload_identity_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `UnauthorizedException` | `amazon_bedrock/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.identities.get_api_key_credential_provider

- **Route**: `POST /identities/GetApiKeyCredentialProvider`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def get_api_key_credential_provider(*, body: IdentitiesGetApiKeyCredentialProviderRequest | IdentitiesGetApiKeyCredentialProviderRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetApiKeyCredentialProviderResponse`
- **Returns (raw)**: `ApiResult[GetApiKeyCredentialProviderResponse, GetApiKeyCredentialProviderErrorBody]`
- **Error**: `GetApiKeyCredentialProviderErrorBody` — **Case A (typed)**
- **Error arms**: `DecryptionFailure` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IdentitiesGetApiKeyCredentialProviderRequest` | `amazon_bedrock/models/identities_get_api_key_credential_provider_request.py` |
| `IdentitiesGetApiKeyCredentialProviderRequestDict` | `amazon_bedrock/models/identities_get_api_key_credential_provider_request.py` |
| `GetApiKeyCredentialProviderResponse` | `amazon_bedrock/models/get_api_key_credential_provider_response.py` |
| `GetApiKeyCredentialProviderErrorBody` | `amazon_bedrock/errors/get_api_key_credential_provider_error.py` |
| `DecryptionFailure` | `amazon_bedrock/models/decryption_failure.py` |
| `UnauthorizedException` | `amazon_bedrock/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.identities.get_consent_portal

- **Route**: `POST /identities/GetConsentPortal`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def get_consent_portal(*, body: IdentitiesGetConsentPortalRequest | IdentitiesGetConsentPortalRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetConsentPortalResponse`
- **Returns (raw)**: `ApiResult[GetConsentPortalResponse, GetConsentPortalErrorBody]`
- **Error**: `GetConsentPortalErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IdentitiesGetConsentPortalRequest` | `amazon_bedrock/models/identities_get_consent_portal_request.py` |
| `IdentitiesGetConsentPortalRequestDict` | `amazon_bedrock/models/identities_get_consent_portal_request.py` |
| `GetConsentPortalResponse` | `amazon_bedrock/models/get_consent_portal_response.py` |
| `GetConsentPortalErrorBody` | `amazon_bedrock/errors/get_consent_portal_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `UnauthorizedException` | `amazon_bedrock/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.identities.get_oauth2_credential_provider

- **Route**: `POST /identities/GetOauth2CredentialProvider`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def get_oauth2_credential_provider(*, body: IdentitiesGetOauth2CredentialProviderRequest | IdentitiesGetOauth2CredentialProviderRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetOauth2CredentialProviderResponse`
- **Returns (raw)**: `ApiResult[GetOauth2CredentialProviderResponse, GetOauth2CredentialProviderErrorBody]`
- **Error**: `GetOauth2CredentialProviderErrorBody` — **Case A (typed)**
- **Error arms**: `DecryptionFailure` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IdentitiesGetOauth2CredentialProviderRequest` | `amazon_bedrock/models/identities_get_oauth2_credential_provider_request.py` |
| `IdentitiesGetOauth2CredentialProviderRequestDict` | `amazon_bedrock/models/identities_get_oauth2_credential_provider_request.py` |
| `GetOauth2CredentialProviderResponse` | `amazon_bedrock/models/get_oauth2_credential_provider_response.py` |
| `GetOauth2CredentialProviderErrorBody` | `amazon_bedrock/errors/get_oauth2_credential_provider_error.py` |
| `DecryptionFailure` | `amazon_bedrock/models/decryption_failure.py` |
| `UnauthorizedException` | `amazon_bedrock/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.identities.get_payment_credential_provider

- **Route**: `POST /identities/GetPaymentCredentialProvider`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def get_payment_credential_provider(*, body: IdentitiesGetPaymentCredentialProviderRequest | IdentitiesGetPaymentCredentialProviderRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetPaymentCredentialProviderResponse`
- **Returns (raw)**: `ApiResult[GetPaymentCredentialProviderResponse, GetPaymentCredentialProviderErrorBody]`
- **Error**: `GetPaymentCredentialProviderErrorBody` — **Case A (typed)**
- **Error arms**: `DecryptionFailure` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IdentitiesGetPaymentCredentialProviderRequest` | `amazon_bedrock/models/identities_get_payment_credential_provider_request.py` |
| `IdentitiesGetPaymentCredentialProviderRequestDict` | `amazon_bedrock/models/identities_get_payment_credential_provider_request.py` |
| `GetPaymentCredentialProviderResponse` | `amazon_bedrock/models/get_payment_credential_provider_response.py` |
| `GetPaymentCredentialProviderErrorBody` | `amazon_bedrock/errors/get_payment_credential_provider_error.py` |
| `DecryptionFailure` | `amazon_bedrock/models/decryption_failure.py` |
| `UnauthorizedException` | `amazon_bedrock/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.identities.get_resource_api_key

- **Route**: `POST /identities/api-key`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_resource_api_key(*, body: IdentitiesApiKeyRequest | IdentitiesApiKeyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetResourceApiKeyResponse`
- **Returns (raw)**: `ApiResult[GetResourceApiKeyResponse, GetResourceApiKeyErrorBody]`
- **Error**: `GetResourceApiKeyErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IdentitiesApiKeyRequest` | `amazon_bedrock/models/identities_api_key_request.py` |
| `IdentitiesApiKeyRequestDict` | `amazon_bedrock/models/identities_api_key_request.py` |
| `GetResourceApiKeyResponse` | `amazon_bedrock/models/get_resource_api_key_response.py` |
| `GetResourceApiKeyErrorBody` | `amazon_bedrock/errors/get_resource_api_key_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `UnauthorizedException` | `amazon_bedrock/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.identities.get_resource_oauth2_token

- **Route**: `POST /identities/oauth2/token`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_resource_oauth2_token(*, body: IdentitiesOauth2TokenRequest | IdentitiesOauth2TokenRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetResourceOauth2TokenResponse`
- **Returns (raw)**: `ApiResult[GetResourceOauth2TokenResponse, GetResourceOauth2TokenErrorBody]`
- **Error**: `GetResourceOauth2TokenErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IdentitiesOauth2TokenRequest` | `amazon_bedrock/models/identities_oauth2_token_request.py` |
| `IdentitiesOauth2TokenRequestDict` | `amazon_bedrock/models/identities_oauth2_token_request.py` |
| `GetResourceOauth2TokenResponse` | `amazon_bedrock/models/get_resource_oauth2_token_response.py` |
| `GetResourceOauth2TokenErrorBody` | `amazon_bedrock/errors/get_resource_oauth2_token_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `UnauthorizedException` | `amazon_bedrock/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.identities.get_resource_payment_token

- **Route**: `POST /identities/payment/token`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_resource_payment_token(*, body: IdentitiesPaymentTokenRequest | IdentitiesPaymentTokenRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetResourcePaymentTokenResponse`
- **Returns (raw)**: `ApiResult[GetResourcePaymentTokenResponse, GetResourcePaymentTokenErrorBody]`
- **Error**: `GetResourcePaymentTokenErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IdentitiesPaymentTokenRequest` | `amazon_bedrock/models/identities_payment_token_request.py` |
| `IdentitiesPaymentTokenRequestDict` | `amazon_bedrock/models/identities_payment_token_request.py` |
| `GetResourcePaymentTokenResponse` | `amazon_bedrock/models/get_resource_payment_token_response.py` |
| `GetResourcePaymentTokenErrorBody` | `amazon_bedrock/errors/get_resource_payment_token_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `UnauthorizedException` | `amazon_bedrock/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.identities.get_token_vault

- **Route**: `POST /identities/get-token-vault`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def get_token_vault(*, body: IdentitiesGetTokenVaultRequest | IdentitiesGetTokenVaultRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetTokenVaultResponse`
- **Returns (raw)**: `ApiResult[GetTokenVaultResponse, GetTokenVaultErrorBody]`
- **Error**: `GetTokenVaultErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IdentitiesGetTokenVaultRequest` | `amazon_bedrock/models/identities_get_token_vault_request.py` |
| `IdentitiesGetTokenVaultRequestDict` | `amazon_bedrock/models/identities_get_token_vault_request.py` |
| `GetTokenVaultResponse` | `amazon_bedrock/models/get_token_vault_response.py` |
| `GetTokenVaultErrorBody` | `amazon_bedrock/errors/get_token_vault_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `UnauthorizedException` | `amazon_bedrock/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.identities.get_workload_access_token

- **Route**: `POST /identities/GetWorkloadAccessToken`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_workload_access_token(*, body: IdentitiesGetWorkloadAccessTokenRequest | IdentitiesGetWorkloadAccessTokenRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetWorkloadAccessTokenResponse`
- **Returns (raw)**: `ApiResult[GetWorkloadAccessTokenResponse, GetWorkloadAccessTokenErrorBody]`
- **Error**: `GetWorkloadAccessTokenErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IdentitiesGetWorkloadAccessTokenRequest` | `amazon_bedrock/models/identities_get_workload_access_token_request.py` |
| `IdentitiesGetWorkloadAccessTokenRequestDict` | `amazon_bedrock/models/identities_get_workload_access_token_request.py` |
| `GetWorkloadAccessTokenResponse` | `amazon_bedrock/models/get_workload_access_token_response.py` |
| `GetWorkloadAccessTokenErrorBody` | `amazon_bedrock/errors/get_workload_access_token_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `UnauthorizedException` | `amazon_bedrock/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.identities.get_workload_access_token_for_jwt

- **Route**: `POST /identities/GetWorkloadAccessTokenForJWT`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_workload_access_token_for_jwt(*, body: IdentitiesGetWorkloadAccessTokenForJwtRequest | IdentitiesGetWorkloadAccessTokenForJwtRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetWorkloadAccessTokenForJwtResponse`
- **Returns (raw)**: `ApiResult[GetWorkloadAccessTokenForJwtResponse, GetWorkloadAccessTokenForJwtErrorBody]`
- **Error**: `GetWorkloadAccessTokenForJwtErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IdentitiesGetWorkloadAccessTokenForJwtRequest` | `amazon_bedrock/models/identities_get_workload_access_token_for_jwt_request.py` |
| `IdentitiesGetWorkloadAccessTokenForJwtRequestDict` | `amazon_bedrock/models/identities_get_workload_access_token_for_jwt_request.py` |
| `GetWorkloadAccessTokenForJwtResponse` | `amazon_bedrock/models/get_workload_access_token_for_jwt_response.py` |
| `GetWorkloadAccessTokenForJwtErrorBody` | `amazon_bedrock/errors/get_workload_access_token_for_jwt_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `UnauthorizedException` | `amazon_bedrock/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.identities.get_workload_access_token_for_user_id

- **Route**: `POST /identities/GetWorkloadAccessTokenForUserId`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_workload_access_token_for_user_id(*, body: IdentitiesGetWorkloadAccessTokenForUserIdRequest | IdentitiesGetWorkloadAccessTokenForUserIdRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetWorkloadAccessTokenForUserIdResponse`
- **Returns (raw)**: `ApiResult[GetWorkloadAccessTokenForUserIdResponse, GetWorkloadAccessTokenForUserIdErrorBody]`
- **Error**: `GetWorkloadAccessTokenForUserIdErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IdentitiesGetWorkloadAccessTokenForUserIdRequest` | `amazon_bedrock/models/identities_get_workload_access_token_for_user_id_request.py` |
| `IdentitiesGetWorkloadAccessTokenForUserIdRequestDict` | `amazon_bedrock/models/identities_get_workload_access_token_for_user_id_request.py` |
| `GetWorkloadAccessTokenForUserIdResponse` | `amazon_bedrock/models/get_workload_access_token_for_user_id_response.py` |
| `GetWorkloadAccessTokenForUserIdErrorBody` | `amazon_bedrock/errors/get_workload_access_token_for_user_id_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `UnauthorizedException` | `amazon_bedrock/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.identities.get_workload_identity

- **Route**: `POST /identities/GetWorkloadIdentity`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def get_workload_identity(*, body: IdentitiesGetWorkloadIdentityRequest | IdentitiesGetWorkloadIdentityRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetWorkloadIdentityResponse`
- **Returns (raw)**: `ApiResult[GetWorkloadIdentityResponse, GetWorkloadIdentityErrorBody]`
- **Error**: `GetWorkloadIdentityErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IdentitiesGetWorkloadIdentityRequest` | `amazon_bedrock/models/identities_get_workload_identity_request.py` |
| `IdentitiesGetWorkloadIdentityRequestDict` | `amazon_bedrock/models/identities_get_workload_identity_request.py` |
| `GetWorkloadIdentityResponse` | `amazon_bedrock/models/get_workload_identity_response.py` |
| `GetWorkloadIdentityErrorBody` | `amazon_bedrock/errors/get_workload_identity_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `UnauthorizedException` | `amazon_bedrock/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.identities.list_api_key_credential_providers

- **Route**: `POST /identities/ListApiKeyCredentialProviders`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def list_api_key_credential_providers(*, body: IdentitiesListApiKeyCredentialProvidersRequest | IdentitiesListApiKeyCredentialProvidersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListApiKeyCredentialProvidersResponse`
- **Returns (raw)**: `ApiResult[ListApiKeyCredentialProvidersResponse, ListApiKeyCredentialProvidersErrorBody]`
- **Error**: `ListApiKeyCredentialProvidersErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IdentitiesListApiKeyCredentialProvidersRequest` | `amazon_bedrock/models/identities_list_api_key_credential_providers_request.py` |
| `IdentitiesListApiKeyCredentialProvidersRequestDict` | `amazon_bedrock/models/identities_list_api_key_credential_providers_request.py` |
| `ListApiKeyCredentialProvidersResponse` | `amazon_bedrock/models/list_api_key_credential_providers_response.py` |
| `ListApiKeyCredentialProvidersErrorBody` | `amazon_bedrock/errors/list_api_key_credential_providers_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `UnauthorizedException` | `amazon_bedrock/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.identities.list_consent_portals

- **Route**: `POST /identities/ListConsentPortals`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def list_consent_portals(*, body: IdentitiesListConsentPortalsRequest | IdentitiesListConsentPortalsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListConsentPortalsResponse`
- **Returns (raw)**: `ApiResult[ListConsentPortalsResponse, ListConsentPortalsErrorBody]`
- **Error**: `ListConsentPortalsErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IdentitiesListConsentPortalsRequest` | `amazon_bedrock/models/identities_list_consent_portals_request.py` |
| `IdentitiesListConsentPortalsRequestDict` | `amazon_bedrock/models/identities_list_consent_portals_request.py` |
| `ListConsentPortalsResponse` | `amazon_bedrock/models/list_consent_portals_response.py` |
| `ListConsentPortalsErrorBody` | `amazon_bedrock/errors/list_consent_portals_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `UnauthorizedException` | `amazon_bedrock/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.identities.list_oauth2_credential_providers

- **Route**: `POST /identities/ListOauth2CredentialProviders`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def list_oauth2_credential_providers(*, body: IdentitiesListOauth2CredentialProvidersRequest | IdentitiesListOauth2CredentialProvidersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListOauth2CredentialProvidersResponse`
- **Returns (raw)**: `ApiResult[ListOauth2CredentialProvidersResponse, ListOauth2CredentialProvidersErrorBody]`
- **Error**: `ListOauth2CredentialProvidersErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IdentitiesListOauth2CredentialProvidersRequest` | `amazon_bedrock/models/identities_list_oauth2_credential_providers_request.py` |
| `IdentitiesListOauth2CredentialProvidersRequestDict` | `amazon_bedrock/models/identities_list_oauth2_credential_providers_request.py` |
| `ListOauth2CredentialProvidersResponse` | `amazon_bedrock/models/list_oauth2_credential_providers_response.py` |
| `ListOauth2CredentialProvidersErrorBody` | `amazon_bedrock/errors/list_oauth2_credential_providers_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `UnauthorizedException` | `amazon_bedrock/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.identities.list_payment_credential_providers

- **Route**: `POST /identities/ListPaymentCredentialProviders`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def list_payment_credential_providers(*, body: IdentitiesListPaymentCredentialProvidersRequest | IdentitiesListPaymentCredentialProvidersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListPaymentCredentialProvidersResponse`
- **Returns (raw)**: `ApiResult[ListPaymentCredentialProvidersResponse, ListPaymentCredentialProvidersErrorBody]`
- **Error**: `ListPaymentCredentialProvidersErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IdentitiesListPaymentCredentialProvidersRequest` | `amazon_bedrock/models/identities_list_payment_credential_providers_request.py` |
| `IdentitiesListPaymentCredentialProvidersRequestDict` | `amazon_bedrock/models/identities_list_payment_credential_providers_request.py` |
| `ListPaymentCredentialProvidersResponse` | `amazon_bedrock/models/list_payment_credential_providers_response.py` |
| `ListPaymentCredentialProvidersErrorBody` | `amazon_bedrock/errors/list_payment_credential_providers_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `UnauthorizedException` | `amazon_bedrock/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.identities.list_workload_identities

- **Route**: `POST /identities/ListWorkloadIdentities`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def list_workload_identities(*, body: IdentitiesListWorkloadIdentitiesRequest | IdentitiesListWorkloadIdentitiesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListWorkloadIdentitiesResponse`
- **Returns (raw)**: `ApiResult[ListWorkloadIdentitiesResponse, ListWorkloadIdentitiesErrorBody]`
- **Error**: `ListWorkloadIdentitiesErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IdentitiesListWorkloadIdentitiesRequest` | `amazon_bedrock/models/identities_list_workload_identities_request.py` |
| `IdentitiesListWorkloadIdentitiesRequestDict` | `amazon_bedrock/models/identities_list_workload_identities_request.py` |
| `ListWorkloadIdentitiesResponse` | `amazon_bedrock/models/list_workload_identities_response.py` |
| `ListWorkloadIdentitiesErrorBody` | `amazon_bedrock/errors/list_workload_identities_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `UnauthorizedException` | `amazon_bedrock/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.identities.reset_token_vault_key_material

- **Route**: `POST /identities/reset-token-vault-key-material`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def reset_token_vault_key_material(*, body: IdentitiesResetTokenVaultKeyMaterialRequest | IdentitiesResetTokenVaultKeyMaterialRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ResetTokenVaultKeyMaterialResponse`
- **Returns (raw)**: `ApiResult[ResetTokenVaultKeyMaterialResponse, ResetTokenVaultKeyMaterialErrorBody]`
- **Error**: `ResetTokenVaultKeyMaterialErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IdentitiesResetTokenVaultKeyMaterialRequest` | `amazon_bedrock/models/identities_reset_token_vault_key_material_request.py` |
| `IdentitiesResetTokenVaultKeyMaterialRequestDict` | `amazon_bedrock/models/identities_reset_token_vault_key_material_request.py` |
| `ResetTokenVaultKeyMaterialResponse` | `amazon_bedrock/models/reset_token_vault_key_material_response.py` |
| `ResetTokenVaultKeyMaterialErrorBody` | `amazon_bedrock/errors/reset_token_vault_key_material_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `UnauthorizedException` | `amazon_bedrock/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.identities.set_token_vault_cmk

- **Route**: `POST /identities/set-token-vault-cmk`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def set_token_vault_cmk(*, body: IdentitiesSetTokenVaultCmkRequest | IdentitiesSetTokenVaultCmkRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SetTokenVaultCmkResponse`
- **Returns (raw)**: `ApiResult[SetTokenVaultCmkResponse, SetTokenVaultCmkErrorBody]`
- **Error**: `SetTokenVaultCmkErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConcurrentModificationException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IdentitiesSetTokenVaultCmkRequest` | `amazon_bedrock/models/identities_set_token_vault_cmk_request.py` |
| `IdentitiesSetTokenVaultCmkRequestDict` | `amazon_bedrock/models/identities_set_token_vault_cmk_request.py` |
| `SetTokenVaultCmkResponse` | `amazon_bedrock/models/set_token_vault_cmk_response.py` |
| `SetTokenVaultCmkErrorBody` | `amazon_bedrock/errors/set_token_vault_cmk_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `UnauthorizedException` | `amazon_bedrock/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConcurrentModificationException` | `amazon_bedrock/models/concurrent_modification_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.identities.update_api_key_credential_provider

- **Route**: `POST /identities/UpdateApiKeyCredentialProvider`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def update_api_key_credential_provider(*, body: IdentitiesUpdateApiKeyCredentialProviderRequest | IdentitiesUpdateApiKeyCredentialProviderRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `UpdateApiKeyCredentialProviderResponse`
- **Returns (raw)**: `ApiResult[UpdateApiKeyCredentialProviderResponse, UpdateApiKeyCredentialProviderErrorBody]`
- **Error**: `UpdateApiKeyCredentialProviderErrorBody` — **Case A (typed)**
- **Error arms**: `DecryptionFailure` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IdentitiesUpdateApiKeyCredentialProviderRequest` | `amazon_bedrock/models/identities_update_api_key_credential_provider_request.py` |
| `IdentitiesUpdateApiKeyCredentialProviderRequestDict` | `amazon_bedrock/models/identities_update_api_key_credential_provider_request.py` |
| `UpdateApiKeyCredentialProviderResponse` | `amazon_bedrock/models/update_api_key_credential_provider_response.py` |
| `UpdateApiKeyCredentialProviderErrorBody` | `amazon_bedrock/errors/update_api_key_credential_provider_error.py` |
| `DecryptionFailure` | `amazon_bedrock/models/decryption_failure.py` |
| `UnauthorizedException` | `amazon_bedrock/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.identities.update_consent_portal

- **Route**: `POST /identities/UpdateConsentPortal`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def update_consent_portal(*, body: IdentitiesUpdateConsentPortalRequest | IdentitiesUpdateConsentPortalRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `UpdateConsentPortalResponse`
- **Returns (raw)**: `ApiResult[UpdateConsentPortalResponse, UpdateConsentPortalErrorBody]`
- **Error**: `UpdateConsentPortalErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IdentitiesUpdateConsentPortalRequest` | `amazon_bedrock/models/identities_update_consent_portal_request.py` |
| `IdentitiesUpdateConsentPortalRequestDict` | `amazon_bedrock/models/identities_update_consent_portal_request.py` |
| `UpdateConsentPortalResponse` | `amazon_bedrock/models/update_consent_portal_response.py` |
| `UpdateConsentPortalErrorBody` | `amazon_bedrock/errors/update_consent_portal_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `UnauthorizedException` | `amazon_bedrock/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.identities.update_oauth2_credential_provider

- **Route**: `POST /identities/UpdateOauth2CredentialProvider`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def update_oauth2_credential_provider(*, body: IdentitiesUpdateOauth2CredentialProviderRequest | IdentitiesUpdateOauth2CredentialProviderRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `UpdateOauth2CredentialProviderResponse`
- **Returns (raw)**: `ApiResult[UpdateOauth2CredentialProviderResponse, UpdateOauth2CredentialProviderErrorBody]`
- **Error**: `UpdateOauth2CredentialProviderErrorBody` — **Case A (typed)**
- **Error arms**: `DecryptionFailure` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IdentitiesUpdateOauth2CredentialProviderRequest` | `amazon_bedrock/models/identities_update_oauth2_credential_provider_request.py` |
| `IdentitiesUpdateOauth2CredentialProviderRequestDict` | `amazon_bedrock/models/identities_update_oauth2_credential_provider_request.py` |
| `UpdateOauth2CredentialProviderResponse` | `amazon_bedrock/models/update_oauth2_credential_provider_response.py` |
| `UpdateOauth2CredentialProviderErrorBody` | `amazon_bedrock/errors/update_oauth2_credential_provider_error.py` |
| `DecryptionFailure` | `amazon_bedrock/models/decryption_failure.py` |
| `UnauthorizedException` | `amazon_bedrock/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.identities.update_payment_credential_provider

- **Route**: `POST /identities/UpdatePaymentCredentialProvider`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def update_payment_credential_provider(*, body: IdentitiesUpdatePaymentCredentialProviderRequest | IdentitiesUpdatePaymentCredentialProviderRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `UpdatePaymentCredentialProviderResponse`
- **Returns (raw)**: `ApiResult[UpdatePaymentCredentialProviderResponse, UpdatePaymentCredentialProviderErrorBody]`
- **Error**: `UpdatePaymentCredentialProviderErrorBody` — **Case A (typed)**
- **Error arms**: `DecryptionFailure` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IdentitiesUpdatePaymentCredentialProviderRequest` | `amazon_bedrock/models/identities_update_payment_credential_provider_request.py` |
| `IdentitiesUpdatePaymentCredentialProviderRequestDict` | `amazon_bedrock/models/identities_update_payment_credential_provider_request.py` |
| `UpdatePaymentCredentialProviderResponse` | `amazon_bedrock/models/update_payment_credential_provider_response.py` |
| `UpdatePaymentCredentialProviderErrorBody` | `amazon_bedrock/errors/update_payment_credential_provider_error.py` |
| `DecryptionFailure` | `amazon_bedrock/models/decryption_failure.py` |
| `UnauthorizedException` | `amazon_bedrock/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.identities.update_workload_identity

- **Route**: `POST /identities/UpdateWorkloadIdentity`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def update_workload_identity(*, body: IdentitiesUpdateWorkloadIdentityRequest | IdentitiesUpdateWorkloadIdentityRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `UpdateWorkloadIdentityResponse`
- **Returns (raw)**: `ApiResult[UpdateWorkloadIdentityResponse, UpdateWorkloadIdentityErrorBody]`
- **Error**: `UpdateWorkloadIdentityErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IdentitiesUpdateWorkloadIdentityRequest` | `amazon_bedrock/models/identities_update_workload_identity_request.py` |
| `IdentitiesUpdateWorkloadIdentityRequestDict` | `amazon_bedrock/models/identities_update_workload_identity_request.py` |
| `UpdateWorkloadIdentityResponse` | `amazon_bedrock/models/update_workload_identity_response.py` |
| `UpdateWorkloadIdentityErrorBody` | `amazon_bedrock/errors/update_workload_identity_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `UnauthorizedException` | `amazon_bedrock/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

