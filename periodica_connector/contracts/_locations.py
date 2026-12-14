"""The data locations of the surface: one per declared source."""

from scion_sdk.surface_contracts import DataLocation

LOCATIONS = (
    DataLocation(
        "pubchem_pubchem_compound",
        ("PubchemCompound",),
        "PERIODICA_PUBCHEM_BASE_URL",
        "pubchem_compound_cid_properties",
        federation_key="id",
    ),
    DataLocation(
        "chebi_chebi_compound",
        ("ChebiCompound",),
        "PERIODICA_CHEBI_BASE_URL",
        "chebi_es_search",
        federation_key="id",
    ),
    DataLocation(
        "chembl_molecules_ch_embl_molecule",
        ("ChEMBLMolecule",),
        "PERIODICA_CHEMBL_BASE_URL",
        "chembl_molecules_molecule_by_id",
        federation_key="id",
    ),
    DataLocation(
        "chembl_bioactivity_ch_embl_bioactivity",
        ("ChEMBLBioactivity",),
        "PERIODICA_CHEMBL_BASE_URL",
        "chembl_bioactivity_target_by_id",
        federation_key="id",
    ),
    DataLocation(
        "cern_opendata_cern_open_data_record",
        ("CERNOpenDataRecord",),
        "PERIODICA_CERN_BASE_URL",
        "cern_opendata_records_search",
        federation_key="id",
    ),
)
