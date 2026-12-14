"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

CHEBI_ES_SEARCH_CONTRACTS = (
    ToolUseContract(
        "chebi-es-search",
        (
            ToolStep(
                "chebi_es_search",
                params=(),
                result=("id",),
                refusals=(
                    Refusal("INVALID_ARGUMENT", "the upstream refused the arguments"),
                    Refusal("UPSTREAM_UNAVAILABLE", "the upstream is unreachable"),
                    Refusal("RATE_LIMITED", "the upstream rate limited the call"),
                    Refusal("TIMEOUT", "the call exceeded its bound"),
                ),
            ),
        ),
    ),
)
CHEBI_ES_SEARCH_LINKS = (
    SurfaceLink(
        "chebi-es-search",
        tools=("chebi_es_search",),
        prompts=("periodica-operator", "periodica-steward"),
        skills=("periodica-operations",),
    ),
)
