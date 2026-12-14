"""MCP connector for Periodica."""

from scion_sdk.connector import Connector

from .api_client import (
    CernOpendataApi,
    ChebiApi,
    ChemblBioactivityApi,
    ChemblMoleculesApi,
    PubchemApi,
)
from .auth import (
    get_cern_opendata_client,
    get_chebi_client,
    get_chembl_bioactivity_client,
    get_chembl_molecules_client,
    get_pubchem_client,
)

connector = Connector(
    api=PubchemApi,
    get_client=get_pubchem_client,
    tool_prefix="pubchem",
    verbose_targets=(
        {"client_cls": ChebiApi, "get_client": get_chebi_client, "prefix": "chebi"},
        {
            "client_cls": ChemblMoleculesApi,
            "get_client": get_chembl_molecules_client,
            "prefix": "chembl_molecules",
        },
        {
            "client_cls": ChemblBioactivityApi,
            "get_client": get_chembl_bioactivity_client,
            "prefix": "chembl_bioactivity",
        },
        {
            "client_cls": CernOpendataApi,
            "get_client": get_cern_opendata_client,
            "prefix": "cern_opendata",
        },
    ),
    instructions="Operate Periodica. Read before you change; confirm before you delete.",
)
