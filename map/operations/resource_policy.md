<!-- Generated file — do not edit; regenerated with the SDK. -->

# ResourcePolicy — operations

Accessor: `client.resource_policy` · Source: `amazon_bedrock/apis/resource_policy.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.resource_policy.delete_resource_policy

- **Route**: `DELETE /resource-policy/{resourceArn}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def delete_resource_policy(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — path `resourceArn`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteResourcePolicyErrorBody]`
- **Error**: `DeleteResourcePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteResourcePolicyErrorBody` | `amazon_bedrock/errors/delete_resource_policy_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.resource_policy.delete_resource_policy_amazon_bedrock_resource_policy_api

- **Route**: `DELETE /resourcepolicy/{resourceArn}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def delete_resource_policy_amazon_bedrock_resource_policy_api(resource_arn: str, *, expected_revision_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — path `resourceArn` · `expected_revision_id` — query `expectedRevisionId`
- **Returns (parsed)**: `BedrockAgentDeleteResourcePolicyResponse`
- **Returns (raw)**: `ApiResult[BedrockAgentDeleteResourcePolicyResponse, DeleteResourcePolicyAmazonBedrockResourcePolicyApiErrorBody]`
- **Error**: `DeleteResourcePolicyAmazonBedrockResourcePolicyApiErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BedrockAgentDeleteResourcePolicyResponse` | `amazon_bedrock/models/bedrock_agent_delete_resource_policy_response.py` |
| `DeleteResourcePolicyAmazonBedrockResourcePolicyApiErrorBody` | `amazon_bedrock/errors/delete_resource_policy_amazon_bedrock_resource_policy_api_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.resource_policy.get_resource_policy

- **Route**: `GET /resource-policy/{resourceArn}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def get_resource_policy(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — path `resourceArn`
- **Returns (parsed)**: `GetResourcePolicyResponse`
- **Returns (raw)**: `ApiResult[GetResourcePolicyResponse, GetResourcePolicyErrorBody]`
- **Error**: `GetResourcePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetResourcePolicyResponse` | `amazon_bedrock/models/get_resource_policy_response.py` |
| `GetResourcePolicyErrorBody` | `amazon_bedrock/errors/get_resource_policy_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.resource_policy.get_resource_policy1

- **Route**: `GET /resourcepolicy/{resourceArn}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def get_resource_policy1(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — path `resourceArn`
- **Returns (parsed)**: `BedrockAgentGetResourcePolicyResponse`
- **Returns (raw)**: `ApiResult[BedrockAgentGetResourcePolicyResponse, GetResourcePolicy1ErrorBody]`
- **Error**: `GetResourcePolicy1ErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BedrockAgentGetResourcePolicyResponse` | `amazon_bedrock/models/bedrock_agent_get_resource_policy_response.py` |
| `GetResourcePolicy1ErrorBody` | `amazon_bedrock/errors/get_resource_policy1_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.resource_policy.put_resource_policy

- **Route**: `POST /resource-policy`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def put_resource_policy(*, body: ResourcePolicyRequest | ResourcePolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `PutResourcePolicyResponse`
- **Returns (raw)**: `ApiResult[PutResourcePolicyResponse, PutResourcePolicyErrorBody]`
- **Error**: `PutResourcePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `ConflictException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ResourcePolicyRequest` | `amazon_bedrock/models/resource_policy_request.py` |
| `ResourcePolicyRequestDict` | `amazon_bedrock/models/resource_policy_request.py` |
| `PutResourcePolicyResponse` | `amazon_bedrock/models/put_resource_policy_response.py` |
| `PutResourcePolicyErrorBody` | `amazon_bedrock/errors/put_resource_policy_error.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.resource_policy.put_resource_policy_amazon_bedrock_resource_policy_api

- **Route**: `PUT /resourcepolicy/{resourceArn}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def put_resource_policy_amazon_bedrock_resource_policy_api(resource_arn: str, *, body: ResourcepolicyRequestPutResourcePolicy | ResourcepolicyRequestPutResourcePolicyDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — path `resourceArn` · `body` — JSON body
- **Returns (parsed)**: `BedrockAgentPutResourcePolicyResponse`
- **Returns (raw)**: `ApiResult[BedrockAgentPutResourcePolicyResponse, PutResourcePolicyAmazonBedrockResourcePolicyApiErrorBody]`
- **Error**: `PutResourcePolicyAmazonBedrockResourcePolicyApiErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ResourcepolicyRequestPutResourcePolicy` | `amazon_bedrock/models/resourcepolicy_request_put_resource_policy.py` |
| `ResourcepolicyRequestPutResourcePolicyDict` | `amazon_bedrock/models/resourcepolicy_request_put_resource_policy.py` |
| `BedrockAgentPutResourcePolicyResponse` | `amazon_bedrock/models/bedrock_agent_put_resource_policy_response.py` |
| `PutResourcePolicyAmazonBedrockResourcePolicyApiErrorBody` | `amazon_bedrock/errors/put_resource_policy_amazon_bedrock_resource_policy_api_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

