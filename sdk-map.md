<!-- Generated file — do not edit; regenerated with the SDK. -->

# SDK map — Amazon Bedrock (Python)

> A generated table of contents for this SDK. Consult this map and its sub-pages to learn signatures, error types, and server/auth wiring **by lookup**. Model shapes and enum values are *not* duplicated here — the map names the module declaring each type; read the shape there. Every name is the emitted spelling, so a wrong one fails at import rather than working silently.

|  |  |
| --- | --- |
| SDK display name | Amazon Bedrock |
| Root package | `amazon_bedrock` |
| Distribution name | `amazon-bedrock` |
| Requires | Python 3.10 or later |
| API spec version | `2023-04-20` |
| Generator | APIMatic |

Staleness check: the API spec version above changes when the SDK is regenerated from a new spec, and the package version is what `pip show` reports for the installed SDK. If a lookup here fails at import, re-read the module named in the row.

All `Source` paths on this map and its sub-pages are relative to the **SDK root** — the directory holding this file and `pyproject.toml` — never to the page that carries them. Open them as-is from the SDK root; if the SDK sits under a subdirectory of a larger repo, prefix that subdirectory.

---

## Getting a client

### Synchronous client

```python
from amazon_bedrock import AmazonBedrockClient

client = AmazonBedrockClient(sigv4="YOUR_API_KEY")

# TODO: call endpoints here -- see api-reference.md

client.close()
```

Alternatively, scope it — `with AmazonBedrockClient(...) as client:` closes the pool on exit.

### Asynchronous client

```python
from asyncio import run

from amazon_bedrock import AsyncAmazonBedrockClient


async def main() -> None:
    client = AsyncAmazonBedrockClient(sigv4="YOUR_API_KEY")
    # TODO: call endpoints here, awaiting each -- see api-reference.md
    await client.aclose()


run(main())
```

Alternatively, scope it — `async with AsyncAmazonBedrockClient(...) as client:` closes the pool on exit.

`AsyncClient` (`amazon_bedrock/async_client.py`) mirrors `Client` method for method, each endpoint method a coroutine. It takes the same keywords, except that each client accepts only its own transport and — where the **Async Type** column differs — only its own flavour.

`Client` and `AsyncClient` are aliases of `AmazonBedrockClient` and `AsyncAmazonBedrockClient` — the names tracebacks and `repr()` show; all four import from the root.

`close()` / `aclose()` closes the transport even when you supplied one via `custom_http_client=` / `custom_async_http_client=`, and a closed client cannot be reused.

Every API group is a property on the client (e.g. `client.ab_tests`). Every constructor argument is optional and keyword-only. Sources: `amazon_bedrock/client.py`, `amazon_bedrock/async_client.py`:

| Keyword | Sync Type | Async Type | Default |
| --- | --- | --- | --- |
| `server_config` | `ServerConfigOrDict \| None` | `ServerConfigOrDict \| None` | `None` |
| `timeout` | `float` | `float` | `30.0` seconds |
| `retry_options` | `int \| RetryOptionsOrDict \| None` | `int \| RetryOptionsOrDict \| None` | `None` |
| `logging_options` | `LoggingOptionsOrDict \| None` | `LoggingOptionsOrDict \| None` | `None` |
| `hooks` | `Sequence[SdkHook] \| SdkHooksDict \| None` | `Sequence[AsyncSdkHook] \| AsyncSdkHooksDict \| None` | `None` |
| `custom_http_client` | `HttpClient \| None` | — | `None` |
| `custom_async_http_client` | — | `AsyncHttpClient \| None` | `None` |
| `sigv4` | `str \| Callable[[], str] \| None` | `str \| Callable[[], Awaitable[str]] \| None` | `None` |

The types those columns name — where each imports from and, for a credentials dict, its keys:

| Type | Import from | Shape |
| --- | --- | --- |
| `ServerConfigOrDict` | `amazon_bedrock.server` | keys as the Servers & auth tables read |
| `RetryOptionsOrDict` | `amazon_bedrock.core` | a retry count, `RetryOptions`, or a dict: `max_retries: int` · `initial_delay: float` · `backoff_factor: float` · `max_delay: float` · `max_jitter: float` · `status_codes_to_retry: frozenset[int]` · `http_methods_to_retry: frozenset[HttpMethod]` |
| `LoggingOptionsOrDict` | `amazon_bedrock.core` | `LoggingOptions` or a dict: `log_request_headers: bool` · `log_response_headers: bool` · `log_request_body: bool` · `body_size_limit: int` · `redaction_placeholder: str` · `unmask_headers: AbstractSet[str]` · `mask_headers: AbstractSet[str]` · `mask_keys: AbstractSet[str]` |
| `SdkHook` | `amazon_bedrock.core` | protocol — `before_request(request: HttpRequest, context: HookContext) -> HttpRequest` · `after_response(response: HttpResponse, context: HookContext) -> HttpResponse`; subclass it and override either, or pass plain functions as an `SdkHooksDict` |
| `SdkHooksDict` | `amazon_bedrock.core` | dict — `on_request`: functions `(HttpRequest, HookContext) -> HttpRequest` · `on_response`: functions `(HttpResponse, HookContext) -> HttpResponse`; both optional, the `on_request` ones run first, any other key is ignored |
| `HttpClient` | `amazon_bedrock.core` | protocol — `send(request: HttpRequest) -> HttpResponse` · `close()`; `send` returns once the head has arrived and never reads the body, and raises `SdkConnectionError` (from `core`; `SdkTimeoutError` for a timeout) when no response arrives, as the response's reads do for a body they cannot deliver, naming the call as `request.method` and `safe_url(request.url)` — anything else it raises is never retried |
| `Callable` | `amazon_bedrock.core` | — |
| `AsyncSdkHook` | `amazon_bedrock.core` | protocol — the same two methods as `async def`, taking `AsyncHookContext` and `AsyncHttpResponse`; `async def` functions go in an `AsyncSdkHooksDict` |
| `AsyncSdkHooksDict` | `amazon_bedrock.core` | dict — the same two keys, each function `async def`, taking `AsyncHookContext` and, for a response, `AsyncHttpResponse` |
| `AsyncHttpClient` | `amazon_bedrock.core` | protocol — `async send(request: HttpRequest) -> AsyncHttpResponse` · `async aclose()`; the same obligation, awaited |
| `Awaitable` | `amazon_bedrock.core` | — |

### Retries — on by default

`retry_options` left at `None` applies the default `RetryOptions` policy below, so an unconfigured client **retries**: a request whose method is in `http_methods_to_retry` is sent again when it gets a status in `status_codes_to_retry`, or no response at all, and the last outcome reaches you only once its retries are spent. A body that cannot be re-sent byte for byte — a streamed file upload — is never retried. `retry_options=0` (or `{"max_retries": 0}`) turns retrying off; a bare count sets `max_retries` and leaves every other field at its default.

`RetryOptions` fields (source: `amazon_bedrock/core/retries.py`). Pass only the fields you change; each one left out takes its default:

| Field | Type | Default |
| --- | --- | --- |
| `max_retries` | `int` | `3` |
| `initial_delay` | `float` (seconds) | `1.0` |
| `backoff_factor` | `float` | `2.0` |
| `max_delay` | `float` (seconds) | `60.0` |
| `max_jitter` | `float` (seconds) | `0.5` |
| `status_codes_to_retry` | `frozenset[int]` | `frozenset({408, 429, 500, 502, 503, 504})` |
| `http_methods_to_retry` | `frozenset[HttpMethod]` | `frozenset({"GET", "HEAD", "PUT", "OPTIONS"})` |

The wait before retry *n* is `initial_delay × backoff_factor^(n−1)` plus up to `max_jitter` of random delay, the sum capped at `max_delay`; a `Retry-After` header replaces it, trimmed to `max_delay`.

A single call overrides two of these through `request_options` (`amazon_bedrock/core/request_options.py`): `max_retries` and `status_codes_to_retry`, each merged over the client's policy field by field — `request_options={"max_retries": 0}` turns retrying off for that one call and leaves every other call alone.

### Logging — off by default

Every HTTP exchange is written through the standard `logging` module under the `amazon_bedrock` logger, and the SDK configures nothing itself. Set that logger's level to turn it on: INFO writes the request line and a 2xx response line, WARNING a non-2xx response line and each retry, ERROR a call that ends in an exception, and DEBUG the header dumps and the request body that the flags below turn on. Or set `AMAZON_BEDROCK_LOG=info|debug` before the process starts: it sets the level, turns the three flags on for `debug`, and adds a stderr handler only where nothing listens.

`LoggingOptions` fields (source: `amazon_bedrock/core/logging.py`). Pass only the fields you change; each one left out takes its default, and a name set you pass replaces its default:

| Field | Type | Default |
| --- | --- | --- |
| `log_request_headers` | `bool` | `False` |
| `log_response_headers` | `bool` | `False` |
| `log_request_body` | `bool` | `False` |
| `body_size_limit` | `int` (bytes) | `32768` |
| `redaction_placeholder` | `str` | `"REDACTED"` |
| `unmask_headers` | `AbstractSet[str]` | `frozenset()` |
| `mask_headers` | `AbstractSet[str]` | `frozenset()` |
| `mask_keys` | `AbstractSet[str]` | `frozenset({"sig", "signature", "access_token", "apikey", "api_key", "client_secret", "password", "refresh_token", "code", "assertion", "client_assertion"})` |

A single call is quietened through `request_options` (`amazon_bedrock/core/request_options.py`): `log_level`, a `logging` level constant, is a floor below which that call's records are not written; it never turns a dump or the body on. A header value prints `REDACTED` unless its name is on the runtime's safe list, a query value unless its key is a paging name, and a form field whose key is in `mask_keys` always; a JSON body prints as sent; a response body is never logged.

### Hooks — none by default

A hook is caller code run on every attempt of every request, retries included (source: `amazon_bedrock/core/hooks.py`). `before_request` runs after authentication and before the request line is logged, and returns the request to send: the one it was given, or a `dataclasses.replace` of it. `after_response` runs after the response line and the 401 check and before the retry decision, and returns the response the call acts on. The client's hooks run first, in order, then the call's.

A single call adds hooks through `request_options` (`amazon_bedrock/core/request_options.py`): `hooks`, a list of hooks or an `SdkHooksDict`, appended to the client's and never replacing them. The client keeps the hooks it was given uncopied, so a list changed after construction is read by the next call. On the async client the per-call options are `AsyncRequestOptions`, whose `hooks` are `AsyncSdkHook` or an `AsyncSdkHooksDict`; a hook of the other flavour is a type error, and nothing is checked at run time.

A hook that raises ends the call with that exception, after any open response is closed. The one exception is `SdkConnectionError` raised from `before_request` naming the call, `safe_url(context.url)`: the attempt is retried as a failed send, under the same method and retry-count rules as a transport failure. Raised from `after_response`, it ends the call like any other exception.

---

## Error-handling model (read once — applies to every operation)

Every operation is reached in two response modes:

- **Parsed call.** Returns the decoded payload and raises `ApiError` on an error status, with the decoded body on `.error` and the status on `.status_code`.
- **Raw call.** Reached through `.with_raw_response`; returns `ApiResult` — `Success` or `Failure` — and never raises for an API error. Read `.payload` on a `Success` or `.error` on a `Failure`; both carry `.status_code` and `.headers`.

Everything a call raises derives from `SdkError`, so one `except SdkError` covers any number of calls; every member names the call as `.method` and `.url` and keeps what caused it on `__cause__`. Besides `ApiError`, three members raise in **both** modes: `ResponseDecodeError` for a body its declared type rejects, `SdkConnectionError` for no usable response (`SdkTimeoutError` when it timed out) and `AuthSchemeError` for a credential that could not be applied. `ApiError` and `ResponseDecodeError` are siblings, so `except ApiError` never catches a 2xx that broke its contract.

What `.error` holds is fixed per operation. There are two cases:

- **Case A — typed error.** The operation documents at least one error status, so `amazon_bedrock/errors/` declares a union alias over the bodies those statuses map to — `RawError` is always its last arm, for any undocumented status — and `.error` is annotated with that alias. Narrow it with a `match` class pattern or `isinstance`. The operation blocks name the alias and the status each arm maps from.
- **Case B — raw error.** The operation documents no error status; `.error` is `RawError` (`amazon_bedrock/core/results.py`): `status_code: int` · `content: bytes` · `text(encoding="utf-8"): str` · `json(): Any`.

Core runtime types (`amazon_bedrock/core/`) — public members with their **declared types**, verbatim from source:

| Type | Public members | Source |
| --- | --- | --- |
| `SdkError` — the root of everything a call raises | `method: HttpMethod` · `url: str` — the path rendered, no query; the cause on `__cause__` | `amazon_bedrock/core/exceptions.py` |
| `ApiError` — raised by every parsed call; `.error` is a Case A alias from `amazon_bedrock/errors/` or `RawError` | `error: E` · `status_code: int` · `headers: Mapping[str, str]` · `method: HttpMethod` · `url: str` | `amazon_bedrock/core/exceptions.py` |
| `ResponseDecodeError` — a body its declared type rejects, in both modes | `status_code: int` · `headers: Mapping[str, str]` · `method` · `url` | `amazon_bedrock/core/exceptions.py` |
| `SdkConnectionError` — no usable response, in both modes | `method` · `url`; the HTTP library's exception on `__cause__` | `amazon_bedrock/core/exceptions.py` |
| `SdkTimeoutError` — the `SdkConnectionError` that timed out | `timeout: float` · `method` · `url` | `amazon_bedrock/core/exceptions.py` |
| `AuthSchemeError` — a credential that could not be applied, in both modes | `scheme_failures: tuple[Exception, ...]` · `method` · `url` | `amazon_bedrock/core/exceptions.py` |
| `ApiResult[T, E]` — returned by every raw call; the `Success[T] \| Failure[E]` union | `payload: T` (on `Success`) · `error: E` (on `Failure`) · `status_code: int` · `headers: Mapping[str, str]` · `method: HttpMethod` · `url: str` (all four on either) | `amazon_bedrock/core/results.py` |
| `RawError` | `status_code: int` · `content: bytes` · `text(encoding="utf-8"): str` · `json(): Any` | `amazon_bedrock/core/results.py` |

Typed error bodies (the arms of a Case A alias) are ordinary models — no special handling. The operation's **Type sources** table gives the module that declares each one; read field names, declared types and JSON aliases there, as for any other model.

```python
try:
    response = client.ab_tests.create_ab_test()
except ApiError as e:
    # Case A — typed error: e.error is CreateAbTestErrorBody.
    match e.error:
        case BedrockAgentcoreValidationException():
            # Handle 400.
            print(e.status_code, e.error)
        case UnauthorizedException():
            # Handle 401.
            print(e.status_code, e.error)
        case ServiceQuotaExceededException():
            # Handle 402.
            print(e.status_code, e.error)
        case AccessDeniedException():
            # Handle 403.
            print(e.status_code, e.error)
        case ConflictException():
            # Handle 409.
            print(e.status_code, e.error)
        case ThrottlingException():
            # Handle 429.
            print(e.status_code, e.error)
        case InternalServerException():
            # Handle 500.
            print(e.status_code, e.error)
        case RawError():
            # Any other error status.
            print(e.status_code, e.error.text())
except ResponseDecodeError as e:
    # Body rejected by its declared type.
    print(f"{e.status_code}: undecodable body ({type(e.__cause__).__name__})")
except SdkTimeoutError as e:
    # No response, body or next event in time.
    print(f"{e.method} {e.url} timed out after {e.timeout} s")
except SdkConnectionError as e:
    # Refused, dropped, or cut off mid-body.
    print(f"{e.method} {e.url} could not connect: {e.__cause__!r}")
except AuthSchemeError as e:
    # A credential could not be applied; one failure per scheme tried.
    for failure in e.scheme_failures:
        print(f"{e.method} {e.url} unauthenticated: {failure}")
except SdkError as e:
    # A member added later.
    print(e)
except Exception as e:
    # Not a call failure: input refused before sending (ValueError), a handler you wrote raising, or a bug here.
    print(f"not a call failure: {e!r}")
    raise e
```

**Raw (`.with_raw_response`) variants: present on every operation** — the same call returns `ApiResult` instead of raising, with the same body on `Failure.error`. Of **505 operations**, **505 are Case A (typed)** and **0 are Case B (raw)**.

---

## Operations — by controller (79 pages, 505 operations)

Each links to a sub-page with one block per operation, headed by its full accessor path: the HTTP verb and route (for a mock, a raw request or a provider-side log — never reconstruct it from the method name), the sync parsed signature with its required positional parameters, each parameter's role and — where it differs — wire name, both return types, and its error case — **Case A** names the alias and the status each arm maps from, **Case B** names `RawError`. Every block also carries a **Type sources** table — every *generated* type it names, with the module that declares it. A runtime type — a file alias, a date/time or byte converter — is not listed there.

**Each block states what is specific to its operation. Everything below holds for every operation, and blocks never restate it — silence means the default applies.**

| Applies to every operation | Stated where |
| --- | --- |
| **Four spellings, one signature** — the same method name and parameters on `Client` and `AsyncClient`, each also reachable through `.with_raw_response`; the async twin is a coroutine to `await`, with the same return types and error case, and where the **Async Type** column differs, pass the type it names | Getting a client |
| **Parsed raises, raw returns** — `ApiError` versus `ApiResult` | Error-handling model |
| **Case B error is always `RawError`** — also the last arm of every Case A alias, where a block's **Error arms** bullet ends in it | Error-handling model |
| **A trailing `request_options`** — keyword-only and optional, for per-call overrides such as a timeout, extra headers, `max_retries`, `status_codes_to_retry`, `log_level` or `hooks`; every signature ends with it | here (`amazon_bedrock/core/request_options.py`), Retries, Logging, Hooks |
| **Each operation names its own server** — this SDK declares several, so every block carries a **Server** bullet with the server's key in `server_config=` | its block |
| **Parameter names are literal** — signatures are generated code verbatim, and everything behind the bare `*` must be passed by name | here |
| **A parameter's wire name is its Python name** — sent as-is on the path, query string, header or body, unless the block's **Params** bullet carries a wire name beside the role | here |

**The operation's behavioural prose lives on the operation itself**, as the method's docstring in the module named at the top of its page, and again in `api-reference.md` with a per-parameter description and a usage sample. Blocks here give you the contract — names, types, shapes, errors. Where an operation's *semantics* decide what you must pass, that is what the docstring settles; read it there rather than filling it in from memory.

Sub-pages chunk per `###` block: each block is self-contained given the table above, and assumes this page is loaded beside it.

| Controller | Class | Ops | Page |
| --- | --- | --- | --- |
| `client.ab_tests` | `AbTests` / `AsyncAbTests` | 5 | [map/operations/ab_tests.md](map/operations/ab_tests.md) |
| `client.actiongroups` | `Actiongroups` / `AsyncActiongroups` | 5 | [map/operations/actiongroups.md](map/operations/actiongroups.md) |
| `client.advanced_prompt_optimization_jobs` | `AdvancedPromptOptimizationJobs` / `AsyncAdvancedPromptOptimizationJobs` | 4 | [map/operations/advanced_prompt_optimization_jobs.md](map/operations/advanced_prompt_optimization_jobs.md) |
| `client.agentaliases` | `Agentaliases` / `AsyncAgentaliases` | 5 | [map/operations/agentaliases.md](map/operations/agentaliases.md) |
| `client.agentcollaborators` | `Agentcollaborators` / `AsyncAgentcollaborators` | 5 | [map/operations/agentcollaborators.md](map/operations/agentcollaborators.md) |
| `client.agents` | `Agents` / `AsyncAgents` | 7 | [map/operations/agents.md](map/operations/agents.md) |
| `client.agentversions` | `Agentversions` / `AsyncAgentversions` | 3 | [map/operations/agentversions.md](map/operations/agentversions.md) |
| `client.aliases` | `Aliases` / `AsyncAliases` | 6 | [map/operations/aliases.md](map/operations/aliases.md) |
| `client.async_invoke` | `AsyncInvoke` / `AsyncAsyncInvoke` | 3 | [map/operations/async_invoke.md](map/operations/async_invoke.md) |
| `client.automated_reasoning_policies` | `AutomatedReasoningPolicies` / `AsyncAutomatedReasoningPolicies` | 5 | [map/operations/automated_reasoning_policies.md](map/operations/automated_reasoning_policies.md) |
| `client.blueprints` | `Blueprints` / `AsyncBlueprints` | 5 | [map/operations/blueprints.md](map/operations/blueprints.md) |
| `client.browser_profiles` | `BrowserProfiles` / `AsyncBrowserProfiles` | 4 | [map/operations/browser_profiles.md](map/operations/browser_profiles.md) |
| `client.browsers` | `Browsers` / `AsyncBrowsers` | 4 | [map/operations/browsers.md](map/operations/browsers.md) |
| `client.build_workflows` | `BuildWorkflows` / `AsyncBuildWorkflows` | 3 | [map/operations/build_workflows.md](map/operations/build_workflows.md) |
| `client.capacity_providers` | `CapacityProviders` / `AsyncCapacityProviders` | 5 | [map/operations/capacity_providers.md](map/operations/capacity_providers.md) |
| `client.code_interpreters` | `CodeInterpreters` / `AsyncCodeInterpreters` | 4 | [map/operations/code_interpreters.md](map/operations/code_interpreters.md) |
| `client.configuration_bundles` | `ConfigurationBundles` / `AsyncConfigurationBundles` | 5 | [map/operations/configuration_bundles.md](map/operations/configuration_bundles.md) |
| `client.connectors` | `Connectors` / `AsyncConnectors` | 4 | [map/operations/connectors.md](map/operations/connectors.md) |
| `client.converse` | `Converse` / `AsyncConverse` | 2 | [map/operations/converse.md](map/operations/converse.md) |
| `client.custom_models` | `CustomModels` / `AsyncCustomModels` | 4 | [map/operations/custom_models.md](map/operations/custom_models.md) |
| `client.data_automation_libraries` | `DataAutomationLibraries` / `AsyncDataAutomationLibraries` | 5 | [map/operations/data_automation_libraries.md](map/operations/data_automation_libraries.md) |
| `client.data_automation_projects` | `DataAutomationProjects` / `AsyncDataAutomationProjects` | 5 | [map/operations/data_automation_projects.md](map/operations/data_automation_projects.md) |
| `client.data_sources` | `DataSources` / `AsyncDataSources` | 5 | [map/operations/data_sources.md](map/operations/data_sources.md) |
| `client.datasets` | `Datasets` / `AsyncDatasets` | 5 | [map/operations/datasets.md](map/operations/datasets.md) |
| `client.documents` | `Documents` / `AsyncDocuments` | 4 | [map/operations/documents.md](map/operations/documents.md) |
| `client.endpoints` | `Endpoints` / `AsyncEndpoints` | 5 | [map/operations/endpoints.md](map/operations/endpoints.md) |
| `client.enforcedguardrailsconfiguration` | `Enforcedguardrailsconfiguration` / `AsyncEnforcedguardrailsconfiguration` | 3 | [map/operations/enforcedguardrailsconfiguration.md](map/operations/enforcedguardrailsconfiguration.md) |
| `client.evaluation_jobs` | `EvaluationJobs` / `AsyncEvaluationJobs` | 4 | [map/operations/evaluation_jobs.md](map/operations/evaluation_jobs.md) |
| `client.evaluations` | `Evaluations` / `AsyncEvaluations` | 5 | [map/operations/evaluations.md](map/operations/evaluations.md) |
| `client.evaluators` | `Evaluators` / `AsyncEvaluators` | 5 | [map/operations/evaluators.md](map/operations/evaluators.md) |
| `client.events` | `Events` / `AsyncEvents` | 4 | [map/operations/events.md](map/operations/events.md) |
| `client.examples` | `Examples` / `AsyncExamples` | 4 | [map/operations/examples.md](map/operations/examples.md) |
| `client.executions` | `Executions` / `AsyncExecutions` | 3 | [map/operations/executions.md](map/operations/executions.md) |
| `client.flows` | `Flows` / `AsyncFlows` | 7 | [map/operations/flows.md](map/operations/flows.md) |
| `client.foundation_models` | `FoundationModels` / `AsyncFoundationModels` | 2 | [map/operations/foundation_models.md](map/operations/foundation_models.md) |
| `client.gateways` | `Gateways` / `AsyncGateways` | 5 | [map/operations/gateways.md](map/operations/gateways.md) |
| `client.guardrails` | `Guardrails` / `AsyncGuardrails` | 6 | [map/operations/guardrails.md](map/operations/guardrails.md) |
| `client.harnesses` | `Harnesses` / `AsyncHarnesses` | 6 | [map/operations/harnesses.md](map/operations/harnesses.md) |
| `client.identities` | `Identities` / `AsyncIdentities` | 35 | [map/operations/identities.md](map/operations/identities.md) |
| `client.imported_models` | `ImportedModels` / `AsyncImportedModels` | 3 | [map/operations/imported_models.md](map/operations/imported_models.md) |
| `client.inference` | `Inference` / `AsyncInference` | 2 | [map/operations/inference.md](map/operations/inference.md) |
| `client.inference_profiles` | `InferenceProfiles` / `AsyncInferenceProfiles` | 4 | [map/operations/inference_profiles.md](map/operations/inference_profiles.md) |
| `client.ingestionjobs` | `Ingestionjobs` / `AsyncIngestionjobs` | 3 | [map/operations/ingestionjobs.md](map/operations/ingestionjobs.md) |
| `client.invocations` | `Invocations` / `AsyncInvocations` | 4 | [map/operations/invocations.md](map/operations/invocations.md) |
| `client.invocationsteps` | `Invocationsteps` / `AsyncInvocationsteps` | 3 | [map/operations/invocationsteps.md](map/operations/invocationsteps.md) |
| `client.knowledge_bases` | `KnowledgeBases` / `AsyncKnowledgeBases` | 10 | [map/operations/knowledge_bases.md](map/operations/knowledge_bases.md) |
| `client.library_ingestion_jobs` | `LibraryIngestionJobs` / `AsyncLibraryIngestionJobs` | 3 | [map/operations/library_ingestion_jobs.md](map/operations/library_ingestion_jobs.md) |
| `client.logging` | `Logging` / `AsyncLogging` | 3 | [map/operations/logging.md](map/operations/logging.md) |
| `client.marketplace_model` | `MarketplaceModel` / `AsyncMarketplaceModel` | 5 | [map/operations/marketplace_model.md](map/operations/marketplace_model.md) |
| `client.memories` | `Memories` / `AsyncMemories` | 4 | [map/operations/memories.md](map/operations/memories.md) |
| `client.memoryrecords` | `Memoryrecords` / `AsyncMemoryrecords` | 6 | [map/operations/memoryrecords.md](map/operations/memoryrecords.md) |
| `client.model_copy_jobs` | `ModelCopyJobs` / `AsyncModelCopyJobs` | 3 | [map/operations/model_copy_jobs.md](map/operations/model_copy_jobs.md) |
| `client.model_customization` | `ModelCustomization` / `AsyncModelCustomization` | 8 | [map/operations/model_customization.md](map/operations/model_customization.md) |
| `client.model_import_jobs` | `ModelImportJobs` / `AsyncModelImportJobs` | 3 | [map/operations/model_import_jobs.md](map/operations/model_import_jobs.md) |
| `client.online_evaluation_configs` | `OnlineEvaluationConfigs` / `AsyncOnlineEvaluationConfigs` | 5 | [map/operations/online_evaluation_configs.md](map/operations/online_evaluation_configs.md) |
| `client.operations` | `Operations` / `AsyncOperations` | 85 | [map/operations/operations.md](map/operations/operations.md) |
| `client.payments` | `Payments` / `AsyncPayments` | 15 | [map/operations/payments.md](map/operations/payments.md) |
| `client.policies` | `Policies` / `AsyncPolicies` | 5 | [map/operations/policies.md](map/operations/policies.md) |
| `client.policy_engines` | `PolicyEngines` / `AsyncPolicyEngines` | 5 | [map/operations/policy_engines.md](map/operations/policy_engines.md) |
| `client.policy_generations` | `PolicyGenerations` / `AsyncPolicyGenerations` | 3 | [map/operations/policy_generations.md](map/operations/policy_generations.md) |
| `client.prompt_routers` | `PromptRouters` / `AsyncPromptRouters` | 4 | [map/operations/prompt_routers.md](map/operations/prompt_routers.md) |
| `client.prompts` | `Prompts` / `AsyncPrompts` | 5 | [map/operations/prompts.md](map/operations/prompts.md) |
| `client.provisioned_model_throughput` | `ProvisionedModelThroughput` / `AsyncProvisionedModelThroughput` | 5 | [map/operations/provisioned_model_throughput.md](map/operations/provisioned_model_throughput.md) |
| `client.provisioned_throughput` | `ProvisionedThroughput` / `AsyncProvisionedThroughput` | 2 | [map/operations/provisioned_throughput.md](map/operations/provisioned_throughput.md) |
| `client.rate_limits` | `RateLimits` / `AsyncRateLimits` | 6 | [map/operations/rate_limits.md](map/operations/rate_limits.md) |
| `client.recommendations` | `Recommendations` / `AsyncRecommendations` | 4 | [map/operations/recommendations.md](map/operations/recommendations.md) |
| `client.records` | `Records` / `AsyncRecords` | 5 | [map/operations/records.md](map/operations/records.md) |
| `client.registries` | `Registries` / `AsyncRegistries` | 5 | [map/operations/registries.md](map/operations/registries.md) |
| `client.resource_policy` | `ResourcePolicy` / `AsyncResourcePolicy` | 6 | [map/operations/resource_policy.md](map/operations/resource_policy.md) |
| `client.retrievalinstructions` | `Retrievalinstructions` / `AsyncRetrievalinstructions` | 5 | [map/operations/retrievalinstructions.md](map/operations/retrievalinstructions.md) |
| `client.rules` | `Rules` / `AsyncRules` | 5 | [map/operations/rules.md](map/operations/rules.md) |
| `client.runtime_endpoints` | `RuntimeEndpoints` / `AsyncRuntimeEndpoints` | 5 | [map/operations/runtime_endpoints.md](map/operations/runtime_endpoints.md) |
| `client.runtimes` | `Runtimes` / `AsyncRuntimes` | 5 | [map/operations/runtimes.md](map/operations/runtimes.md) |
| `client.sessions` | `Sessions` / `AsyncSessions` | 19 | [map/operations/sessions.md](map/operations/sessions.md) |
| `client.stop` | `Stop` / `AsyncStop` | 7 | [map/operations/stop.md](map/operations/stop.md) |
| `client.targets` | `Targets` / `AsyncTargets` | 5 | [map/operations/targets.md](map/operations/targets.md) |
| `client.test_cases` | `TestCases` / `AsyncTestCases` | 5 | [map/operations/test_cases.md](map/operations/test_cases.md) |
| `client.versions` | `Versions` / `AsyncVersions` | 15 | [map/operations/versions.md](map/operations/versions.md) |
| `client.vpcconfigurations` | `Vpcconfigurations` / `AsyncVpcconfigurations` | 4 | [map/operations/vpcconfigurations.md](map/operations/vpcconfigurations.md) |

---

## Models — where they live, how to build them

**Shapes live only in the source.** Every module under `amazon_bedrock/models/` declares one type plus its input companion, and every module under `amazon_bedrock/errors/` one alias plus the mapper that builds it; no two share a name. Take a type's module from the operation's **Type sources** table. When no retrieved chunk names it, the module is the type name in snake_case under the kind's directory below (`A2ADescriptor` ↔ `a2_a_descriptor.py`; an error alias drops its `Body` suffix: `AddDatasetExamplesErrorBody` ↔ `add_dataset_examples_error.py`). Never grep for a type.

| Group | Count | Directory (module = `<type_name>.py`) |
| --- | --- | --- |
| Models (`SdkBaseModel` pydantic classes) | 2500 | `amazon_bedrock/models/` |
| Enums (`Enum` over `str`) — Python member names + wire values | 747 | `amazon_bedrock/models/enums/` |
| Error aliases (one per Case A operation) | 505 | `amazon_bedrock/errors/` |

Conventions: a model is a `SdkBaseModel` (pydantic) class; a field whose wire name differs from its Python name carries it as `Field(alias=…)` (`agent_card` ↔ `"agentCard"`) — read the alias off the field rather than deriving it. An omittable field is annotated `Optional[T]` and defaults to `UNSET`, and one that may also be explicitly null is `OptionalNullable[T]`; both come from `core` and neither is `typing.Optional` — there is no `None` arm unless the spec declared the property nullable, so passing `None` to the first is a type error rather than a value that serializes.

Every model and enum also has an **input companion**, exported beside it from the same package (`A2ADescriptor` ↔ `A2ADescriptorDict`). Wherever a signature names the companion you may pass either the model instance or a plain dict with the same keys, whichever reads better at the call site. An enum is a real `Enum` subclass over `str`; its companion is spelled `<Name>OrStr` or `<Name>OrInt` (`Access` ↔ `AccessOrStr`) and additionally accepts a wire value this SDK version does not know.

Import paths by content type (`from <package> import <Name>`):

| Contents | Import from |
| --- | --- |
| Client (root) | `amazon_bedrock` |
| Operation controllers | `amazon_bedrock.apis` |
| Models | `amazon_bedrock.models` |
| Enums | `amazon_bedrock.models.enums` |
| Error aliases | `amazon_bedrock.errors` |
| Core runtime (`SdkError`, `ApiError`, `ApiResult`, `RawError`, …) | `amazon_bedrock.core` |

---

## Servers & auth

**API key (header `Authorization`).** Pass `sigv4="<api_key>"`, or a function returning it; sent as the `Authorization` request header. A function is called on every request (an `async def` on the async client) and must return the credential: one that returns `None` or an empty string raises `AuthSchemeError` before anything is sent, as an empty string passed directly does. Left unset in code, it is read from `AMAZON_BEDROCK_SIGV4`.

Operation blocks name their scheme in an **Auth** bullet; an operation whose spec declares no scheme carries no such bullet.

- `AND` — every scheme listed must be configured for the call to succeed.
- `OR` — any one of the schemes listed can be used; the first one you configured is the one sent, in the order listed.

A credential an operation requires but you did not configure fails that call with `AuthSchemeError` before anything is sent, naming the missing keyword; it is never sent anonymously. A keyword left unset in code is read from its environment variables once, when the client is built; a blank variable counts as unset, and a credentials object is read only when every member it requires is set. A `401` to a token the SDK issued drops that token and re-sends the call once with a fresh one; a `401` to a Basic, bearer or API-key credential is returned as it is.

**One environment.** The spec declares a single environment, so no `environment` keyword exists and there is nothing to select.

**8 servers.** Base-URL templates and override points (`amazon_bedrock/server/server_config.py`):

| Server | Base URL | Override point |
| --- | --- | --- |
| `default` | `https://bedrock-agentcore.{region}.amazonaws.com` | `{"default": {"base_url": …}}` |
| `default_amazon_bedrock_actiongroups_api` | `https://bedrock-agent.{region}.amazonaws.com` | `{"default_amazon_bedrock_actiongroups_api": {"base_url": …}}` |
| `default_amazon_bedrock_advanced_prompt_optimization_jobs_api` | `https://bedrock.{region}.amazonaws.com` | `{"default_amazon_bedrock_advanced_prompt_optimization_jobs_api": {"base_url": …}}` |
| `secondary` | `https://bedrock-agent-runtime.{region}.amazonaws.com` | `{"secondary": {"base_url": …}}` |
| `default_amazon_bedrock_async_invoke_api` | `https://bedrock-runtime.{region}.amazonaws.com` | `{"default_amazon_bedrock_async_invoke_api": {"base_url": …}}` |
| `default_amazon_bedrock_blueprints_api` | `https://bedrock-data-automation.{region}.amazonaws.com` | `{"default_amazon_bedrock_blueprints_api": {"base_url": …}}` |
| `default_amazon_bedrock_browser_profiles_api` | `https://bedrock-agentcore-control.{region}.amazonaws.com` | `{"default_amazon_bedrock_browser_profiles_api": {"base_url": …}}` |
| `secondary_amazon_bedrock_operations_api` | `https://bedrock-data-automation-runtime.{region}.amazonaws.com` | `{"secondary_amazon_bedrock_operations_api": {"base_url": …}}` |

`default` template variables: `{region}` defaults to `"us-east-1"` — override `{"default": {"region": …}}`.

`default_amazon_bedrock_actiongroups_api` template variables: `{region}` defaults to `"us-east-1"` — override `{"default_amazon_bedrock_actiongroups_api": {"region": …}}`.

`default_amazon_bedrock_advanced_prompt_optimization_jobs_api` template variables: `{region}` defaults to `"us-east-1"` — override `{"default_amazon_bedrock_advanced_prompt_optimization_jobs_api": {"region": …}}`.

`secondary` template variables: `{region}` defaults to `"us-east-1"` — override `{"secondary": {"region": …}}`.

`default_amazon_bedrock_async_invoke_api` template variables: `{region}` defaults to `"us-east-1"` — override `{"default_amazon_bedrock_async_invoke_api": {"region": …}}`.

`default_amazon_bedrock_blueprints_api` template variables: `{region}` defaults to `"us-east-1"` — override `{"default_amazon_bedrock_blueprints_api": {"region": …}}`.

`default_amazon_bedrock_browser_profiles_api` template variables: `{region}` defaults to `"us-east-1"` — override `{"default_amazon_bedrock_browser_profiles_api": {"region": …}}`.

`secondary_amazon_bedrock_operations_api` template variables: `{region}` defaults to `"us-east-1"` — override `{"secondary_amazon_bedrock_operations_api": {"region": …}}`.

Override any of these by passing `server_config=` a dict nested exactly as the columns above read — `{"default": {"base_url": …}}` — with each row's variables sitting beside its `base_url`.

