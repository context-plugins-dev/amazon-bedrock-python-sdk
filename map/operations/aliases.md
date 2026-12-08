<!-- Generated file — do not edit; regenerated with the SDK. -->

# Aliases — operations

Accessor: `client.aliases` · Source: `amazon_bedrock/apis/aliases.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.aliases.create_flow_alias

- **Route**: `POST /flows/{flowIdentifier}/aliases`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def create_flow_alias(flow_identifier: str, *, body: FlowsAliasesRequest | FlowsAliasesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `flow_identifier`
- **Params**: `flow_identifier` — path `flowIdentifier` · `body` — JSON body
- **Returns (parsed)**: `CreateFlowAliasResponse`
- **Returns (raw)**: `ApiResult[CreateFlowAliasResponse, CreateFlowAliasErrorBody]`
- **Error**: `CreateFlowAliasErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FlowsAliasesRequest` | `amazon_bedrock/models/flows_aliases_request.py` |
| `FlowsAliasesRequestDict` | `amazon_bedrock/models/flows_aliases_request.py` |
| `CreateFlowAliasResponse` | `amazon_bedrock/models/create_flow_alias_response.py` |
| `CreateFlowAliasErrorBody` | `amazon_bedrock/errors/create_flow_alias_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.aliases.delete_flow_alias

- **Route**: `DELETE /flows/{flowIdentifier}/aliases/{aliasIdentifier}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def delete_flow_alias(flow_identifier: str, alias_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `flow_identifier`, `alias_identifier`
- **Params**: `flow_identifier` — path `flowIdentifier` · `alias_identifier` — path `aliasIdentifier`
- **Returns (parsed)**: `DeleteFlowAliasResponse`
- **Returns (raw)**: `ApiResult[DeleteFlowAliasResponse, DeleteFlowAliasErrorBody]`
- **Error**: `DeleteFlowAliasErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteFlowAliasResponse` | `amazon_bedrock/models/delete_flow_alias_response.py` |
| `DeleteFlowAliasErrorBody` | `amazon_bedrock/errors/delete_flow_alias_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.aliases.get_flow_alias

- **Route**: `GET /flows/{flowIdentifier}/aliases/{aliasIdentifier}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def get_flow_alias(flow_identifier: str, alias_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `flow_identifier`, `alias_identifier`
- **Params**: `flow_identifier` — path `flowIdentifier` · `alias_identifier` — path `aliasIdentifier`
- **Returns (parsed)**: `GetFlowAliasResponse`
- **Returns (raw)**: `ApiResult[GetFlowAliasResponse, GetFlowAliasErrorBody]`
- **Error**: `GetFlowAliasErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetFlowAliasResponse` | `amazon_bedrock/models/get_flow_alias_response.py` |
| `GetFlowAliasErrorBody` | `amazon_bedrock/errors/get_flow_alias_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.aliases.invoke_flow

- **Route**: `POST /flows/{flowIdentifier}/aliases/{flowAliasIdentifier}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def invoke_flow(flow_identifier: str, flow_alias_identifier: str, *, body: FlowsAliasesRequestInvokeFlow | FlowsAliasesRequestInvokeFlowDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `flow_identifier`, `flow_alias_identifier`
- **Params**: `flow_identifier` — path `flowIdentifier` · `flow_alias_identifier` — path `flowAliasIdentifier` · `body` — JSON body
- **Returns (parsed)**: `InvokeFlowResponse`
- **Returns (raw)**: `ApiResult[InvokeFlowResponse, InvokeFlowErrorBody]`
- **Error**: `InvokeFlowErrorBody` — **Case A (typed)**
- **Error arms**: `ServiceQuotaExceededException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `DependencyFailedException` [424] · `ThrottlingException` [429] · `BedrockAgentRuntimeInternalServerException` [500] · `BadGatewayException` [502] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FlowsAliasesRequestInvokeFlow` | `amazon_bedrock/models/flows_aliases_request_invoke_flow.py` |
| `FlowsAliasesRequestInvokeFlowDict` | `amazon_bedrock/models/flows_aliases_request_invoke_flow.py` |
| `InvokeFlowResponse` | `amazon_bedrock/models/invoke_flow_response.py` |
| `InvokeFlowErrorBody` | `amazon_bedrock/errors/invoke_flow_error.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `DependencyFailedException` | `amazon_bedrock/models/dependency_failed_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `BedrockAgentRuntimeInternalServerException` | `amazon_bedrock/models/bedrock_agent_runtime_internal_server_exception.py` |
| `BadGatewayException` | `amazon_bedrock/models/bad_gateway_exception.py` |

### client.aliases.list_flow_aliases

- **Route**: `GET /flows/{flowIdentifier}/aliases`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def list_flow_aliases(flow_identifier: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `flow_identifier`
- **Params**: `flow_identifier` — path `flowIdentifier` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListFlowAliasesResponse`
- **Returns (raw)**: `ApiResult[ListFlowAliasesResponse, ListFlowAliasesErrorBody]`
- **Error**: `ListFlowAliasesErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListFlowAliasesResponse` | `amazon_bedrock/models/list_flow_aliases_response.py` |
| `ListFlowAliasesErrorBody` | `amazon_bedrock/errors/list_flow_aliases_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.aliases.update_flow_alias

- **Route**: `PUT /flows/{flowIdentifier}/aliases/{aliasIdentifier}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def update_flow_alias(flow_identifier: str, alias_identifier: str, *, body: FlowsAliasesRequestUpdateFlowAlias | FlowsAliasesRequestUpdateFlowAliasDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `flow_identifier`, `alias_identifier`
- **Params**: `flow_identifier` — path `flowIdentifier` · `alias_identifier` — path `aliasIdentifier` · `body` — JSON body
- **Returns (parsed)**: `UpdateFlowAliasResponse`
- **Returns (raw)**: `ApiResult[UpdateFlowAliasResponse, UpdateFlowAliasErrorBody]`
- **Error**: `UpdateFlowAliasErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FlowsAliasesRequestUpdateFlowAlias` | `amazon_bedrock/models/flows_aliases_request_update_flow_alias.py` |
| `FlowsAliasesRequestUpdateFlowAliasDict` | `amazon_bedrock/models/flows_aliases_request_update_flow_alias.py` |
| `UpdateFlowAliasResponse` | `amazon_bedrock/models/update_flow_alias_response.py` |
| `UpdateFlowAliasErrorBody` | `amazon_bedrock/errors/update_flow_alias_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

