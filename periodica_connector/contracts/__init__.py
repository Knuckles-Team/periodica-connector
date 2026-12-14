"""The contracts package: the served tuples, assembled one resource at a time."""

from scion_sdk.surface_contracts import BusinessRole

from ._locations import LOCATIONS as LOCATIONS
from .cern_opendata_api import CERN_OPENDATA_API_CONTRACTS, CERN_OPENDATA_API_LINKS
from .chebi_compound import CHEBI_COMPOUND_CONTRACTS, CHEBI_COMPOUND_LINKS
from .chebi_es_search import CHEBI_ES_SEARCH_CONTRACTS, CHEBI_ES_SEARCH_LINKS
from .chebi_ontology import CHEBI_ONTOLOGY_CONTRACTS, CHEBI_ONTOLOGY_LINKS
from .chebi_sources_list import CHEBI_SOURCES_LIST_CONTRACTS, CHEBI_SOURCES_LIST_LINKS
from .chembl_bioactivity_activity import (
    CHEMBL_BIOACTIVITY_ACTIVITY_CONTRACTS,
    CHEMBL_BIOACTIVITY_ACTIVITY_LINKS,
)
from .chembl_bioactivity_assay import (
    CHEMBL_BIOACTIVITY_ASSAY_CONTRACTS,
    CHEMBL_BIOACTIVITY_ASSAY_LINKS,
)
from .chembl_bioactivity_target import (
    CHEMBL_BIOACTIVITY_TARGET_CONTRACTS,
    CHEMBL_BIOACTIVITY_TARGET_LINKS,
)
from .chembl_molecules_molecule import (
    CHEMBL_MOLECULES_MOLECULE_CONTRACTS,
    CHEMBL_MOLECULES_MOLECULE_LINKS,
)
from .pubchem_rest import PUBCHEM_REST_CONTRACTS, PUBCHEM_REST_LINKS

CONTRACTS = (
    *PUBCHEM_REST_CONTRACTS,
    *CHEBI_ES_SEARCH_CONTRACTS,
    *CHEBI_COMPOUND_CONTRACTS,
    *CHEBI_ONTOLOGY_CONTRACTS,
    *CHEBI_SOURCES_LIST_CONTRACTS,
    *CHEMBL_MOLECULES_MOLECULE_CONTRACTS,
    *CHEMBL_BIOACTIVITY_TARGET_CONTRACTS,
    *CHEMBL_BIOACTIVITY_ASSAY_CONTRACTS,
    *CHEMBL_BIOACTIVITY_ACTIVITY_CONTRACTS,
    *CERN_OPENDATA_API_CONTRACTS,
)
LINKS = (
    *PUBCHEM_REST_LINKS,
    *CHEBI_ES_SEARCH_LINKS,
    *CHEBI_COMPOUND_LINKS,
    *CHEBI_ONTOLOGY_LINKS,
    *CHEBI_SOURCES_LIST_LINKS,
    *CHEMBL_MOLECULES_MOLECULE_LINKS,
    *CHEMBL_BIOACTIVITY_TARGET_LINKS,
    *CHEMBL_BIOACTIVITY_ASSAY_LINKS,
    *CHEMBL_BIOACTIVITY_ACTIVITY_LINKS,
    *CERN_OPENDATA_API_LINKS,
)
ROLES = (
    BusinessRole(
        "steward",
        tasks=(
            "pubchem-rest",
            "chebi-es-search",
            "chebi-compound",
            "chebi-ontology",
            "chebi-sources-list",
            "chembl_molecules-molecule",
            "chembl_bioactivity-target",
            "chembl_bioactivity-assay",
            "chembl_bioactivity-activity",
            "cern_opendata-api",
        ),
    ),
)
