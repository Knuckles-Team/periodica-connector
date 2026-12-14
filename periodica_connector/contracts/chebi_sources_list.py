"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

CHEBI_SOURCES_LIST_CONTRACTS = (
    ToolUseContract(
        "chebi-sources-list",
        (
            ToolStep(
                "chebi_sources_list",
                params=(),
                result=("id",),
                refusals=(
                    Refusal("UPSTREAM_UNAVAILABLE", "the upstream is unreachable"),
                    Refusal("RATE_LIMITED", "the upstream rate limited the call"),
                    Refusal("TIMEOUT", "the call exceeded its bound"),
                ),
            ),
        ),
    ),
)
CHEBI_SOURCES_LIST_LINKS = (
    SurfaceLink(
        "chebi-sources-list",
        tools=("chebi_sources_list",),
        prompts=("periodica-operator", "periodica-steward"),
        skills=("periodica-operations",),
    ),
)
