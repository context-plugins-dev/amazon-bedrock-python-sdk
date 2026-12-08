<!-- Generated file — do not edit; regenerated with the SDK. -->

# Flows — operations

Accessor: `client.flows` · Source: `amazon_bedrock/apis/flows.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.flows.create_flow

- **Route**: `POST /flows/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def create_flow(*, body: FlowsRequestCreateFlow | FlowsRequestCreateFlowDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateFlowResponse`
- **Returns (raw)**: `ApiResult[CreateFlowResponse, CreateFlowErrorBody]`
- **Error**: `CreateFlowErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FlowsRequestCreateFlow` | `amazon_bedrock/models/flows_request_create_flow.py` |
| `FlowsRequestCreateFlowDict` | `amazon_bedrock/models/flows_request_create_flow.py` |
| `CreateFlowResponse` | `amazon_bedrock/models/create_flow_response.py` |
| `CreateFlowErrorBody` | `amazon_bedrock/errors/create_flow_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.flows.delete_flow

- **Route**: `DELETE /flows/{flowIdentifier}/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def delete_flow(flow_identifier: str, *, skip_resource_in_use_check: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `flow_identifier`
- **Params**: `flow_identifier` — path `flowIdentifier` · `skip_resource_in_use_check` — query `skipResourceInUseCheck`
- **Returns (parsed)**: `DeleteFlowResponse`
- **Returns (raw)**: `ApiResult[DeleteFlowResponse, DeleteFlowErrorBody]`
- **Error**: `DeleteFlowErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteFlowResponse` | `amazon_bedrock/models/delete_flow_response.py` |
| `DeleteFlowErrorBody` | `amazon_bedrock/errors/delete_flow_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.flows.get_flow

- **Route**: `GET /flows/{flowIdentifier}/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def get_flow(flow_identifier: str, *, included_data: IncludedDataOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `flow_identifier`
- **Params**: `flow_identifier` — path `flowIdentifier` · `included_data` — query `includedData`
- **Returns (parsed)**: `GetFlowResponse`
- **Returns (raw)**: `ApiResult[GetFlowResponse, GetFlowErrorBody]`
- **Error**: `GetFlowErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IncludedDataOrStr` | `amazon_bedrock/models/enums/included_data.py` |
| `GetFlowResponse` | `amazon_bedrock/models/get_flow_response.py` |
| `GetFlowErrorBody` | `amazon_bedrock/errors/get_flow_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.flows.list_flows

- **Route**: `GET /flows/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def list_flows(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListFlowsResponse`
- **Returns (raw)**: `ApiResult[ListFlowsResponse, ListFlowsErrorBody]`
- **Error**: `ListFlowsErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListFlowsResponse` | `amazon_bedrock/models/list_flows_response.py` |
| `ListFlowsErrorBody` | `amazon_bedrock/errors/list_flows_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.flows.prepare_flow

- **Route**: `POST /flows/{flowIdentifier}/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def prepare_flow(flow_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `flow_identifier`
- **Params**: `flow_identifier` — path `flowIdentifier`
- **Returns (parsed)**: `PrepareFlowResponse`
- **Returns (raw)**: `ApiResult[PrepareFlowResponse, PrepareFlowErrorBody]`
- **Error**: `PrepareFlowErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PrepareFlowResponse` | `amazon_bedrock/models/prepare_flow_response.py` |
| `PrepareFlowErrorBody` | `amazon_bedrock/errors/prepare_flow_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.flows.update_flow

- **Route**: `PUT /flows/{flowIdentifier}/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def update_flow(flow_identifier: str, *, body: FlowsRequest | FlowsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `flow_identifier`
- **Params**: `flow_identifier` — path `flowIdentifier` · `body` — JSON body
- **Returns (parsed)**: `UpdateFlowResponse`
- **Returns (raw)**: `ApiResult[UpdateFlowResponse, UpdateFlowErrorBody]`
- **Error**: `UpdateFlowErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FlowsRequest` | `amazon_bedrock/models/flows_request.py` |
| `FlowsRequestDict` | `amazon_bedrock/models/flows_request.py` |
| `UpdateFlowResponse` | `amazon_bedrock/models/update_flow_response.py` |
| `UpdateFlowErrorBody` | `amazon_bedrock/errors/update_flow_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.flows.validate_flow_definition

- **Route**: `POST /flows/validate-definition`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def validate_flow_definition(*, body: LoopFlowNodeConfiguration | LoopFlowNodeConfigurationDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ValidateFlowDefinitionResponse`
- **Returns (raw)**: `ApiResult[ValidateFlowDefinitionResponse, ValidateFlowDefinitionErrorBody]`
- **Error**: `ValidateFlowDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `LoopFlowNodeConfiguration` | `amazon_bedrock/models/loop_flow_node_configuration.py` |
| `LoopFlowNodeConfigurationDict` | `amazon_bedrock/models/loop_flow_node_configuration.py` |
| `ValidateFlowDefinitionResponse` | `amazon_bedrock/models/validate_flow_definition_response.py` |
| `ValidateFlowDefinitionErrorBody` | `amazon_bedrock/errors/validate_flow_definition_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

