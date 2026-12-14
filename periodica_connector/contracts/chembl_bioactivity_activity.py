"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

CHEMBL_BIOACTIVITY_ACTIVITY_CONTRACTS = (
    ToolUseContract(
        "chembl_bioactivity-activity",
        (
            ToolStep(
                "chembl_bioactivity_activity_by_id",
                params=("activity_id",),
                result=("id",),
                refusals=(
                    Refusal("NOT_FOUND", "no record has the id"),
                    Refusal("INVALID_ARGUMENT", "the upstream refused the arguments"),
                    Refusal("UPSTREAM_UNAVAILABLE", "the upstream is unreachable"),
                    Refusal("RATE_LIMITED", "the upstream rate limited the call"),
                    Refusal("TIMEOUT", "the call exceeded its bound"),
                ),
            ),
            ToolStep(
                "chembl_bioactivity_activity_search",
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
CHEMBL_BIOACTIVITY_ACTIVITY_LINKS = (
    SurfaceLink(
        "chembl_bioactivity-activity",
        tools=(
            "chembl_bioactivity_activity_by_id",
            "chembl_bioactivity_activity_search",
        ),
        prompts=("periodica-operator", "periodica-steward"),
        skills=("periodica-operations",),
    ),
)
