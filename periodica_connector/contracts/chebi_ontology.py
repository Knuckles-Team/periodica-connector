"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

CHEBI_ONTOLOGY_CONTRACTS = (
    ToolUseContract(
        "chebi-ontology",
        (
            ToolStep(
                "chebi_ontology_children",
                params=("chebi_id",),
                result=("id",),
                refusals=(
                    Refusal("NOT_FOUND", "no record has the id"),
                    Refusal("INVALID_ARGUMENT", "the upstream refused the arguments"),
                    Refusal("UPSTREAM_UNAVAILABLE", "the upstream is unreachable"),
                    Refusal("RATE_LIMITED", "the upstream rate limited the call"),
                    Refusal("TIMEOUT", "the call exceeded its bound"),
                ),
            ),
        ),
    ),
)
CHEBI_ONTOLOGY_LINKS = (
    SurfaceLink(
        "chebi-ontology",
        tools=("chebi_ontology_children",),
        prompts=("periodica-operator", "periodica-steward"),
        skills=("periodica-operations",),
    ),
)
