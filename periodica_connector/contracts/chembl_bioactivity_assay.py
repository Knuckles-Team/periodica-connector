"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

CHEMBL_BIOACTIVITY_ASSAY_CONTRACTS = (
    ToolUseContract(
        "chembl_bioactivity-assay",
        (
            ToolStep(
                "chembl_bioactivity_assay_by_id",
                params=("assay_id",),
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
CHEMBL_BIOACTIVITY_ASSAY_LINKS = (
    SurfaceLink(
        "chembl_bioactivity-assay",
        tools=("chembl_bioactivity_assay_by_id",),
        prompts=("periodica-operator", "periodica-steward"),
        skills=("periodica-operations",),
    ),
)
