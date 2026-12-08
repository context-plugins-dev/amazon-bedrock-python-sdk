<!-- Generated file — do not edit; regenerated with the SDK. -->

# Enforcedguardrailsconfiguration — operations

Accessor: `client.enforcedguardrailsconfiguration` · Source: `amazon_bedrock/apis/enforcedguardrailsconfiguration.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.enforcedguardrailsconfiguration.delete_enforced_guardrail_configuration

- **Route**: `DELETE /enforcedGuardrailsConfiguration/{configId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def delete_enforced_guardrail_configuration(config_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `config_id`
- **Params**: `config_id` — path `configId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteEnforcedGuardrailConfigurationErrorBody]`
- **Error**: `DeleteEnforcedGuardrailConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteEnforcedGuardrailConfigurationErrorBody` | `amazon_bedrock/errors/delete_enforced_guardrail_configuration_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.enforcedguardrailsconfiguration.list_enforced_guardrails_configuration

- **Route**: `GET /enforcedGuardrailsConfiguration`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def list_enforced_guardrails_configuration(*, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken`
- **Returns (parsed)**: `ListEnforcedGuardrailsConfigurationResponse`
- **Returns (raw)**: `ApiResult[ListEnforcedGuardrailsConfigurationResponse, ListEnforcedGuardrailsConfigurationErrorBody]`
- **Error**: `ListEnforcedGuardrailsConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListEnforcedGuardrailsConfigurationResponse` | `amazon_bedrock/models/list_enforced_guardrails_configuration_response.py` |
| `ListEnforcedGuardrailsConfigurationErrorBody` | `amazon_bedrock/errors/list_enforced_guardrails_configuration_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.enforcedguardrailsconfiguration.put_enforced_guardrail_configuration

- **Route**: `PUT /enforcedGuardrailsConfiguration`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def put_enforced_guardrail_configuration(*, body: EnforcedGuardrailsConfigurationRequest | EnforcedGuardrailsConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `PutEnforcedGuardrailConfigurationResponse`
- **Returns (raw)**: `ApiResult[PutEnforcedGuardrailConfigurationResponse, PutEnforcedGuardrailConfigurationErrorBody]`
- **Error**: `PutEnforcedGuardrailConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ConflictException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EnforcedGuardrailsConfigurationRequest` | `amazon_bedrock/models/enforced_guardrails_configuration_request.py` |
| `EnforcedGuardrailsConfigurationRequestDict` | `amazon_bedrock/models/enforced_guardrails_configuration_request.py` |
| `PutEnforcedGuardrailConfigurationResponse` | `amazon_bedrock/models/put_enforced_guardrail_configuration_response.py` |
| `PutEnforcedGuardrailConfigurationErrorBody` | `amazon_bedrock/errors/put_enforced_guardrail_configuration_error.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

