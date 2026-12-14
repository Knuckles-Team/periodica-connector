"""Declared data sources: typed data the SDK reads with `load_declaration`."""

from scion_sdk.ingest.live_declaration import source_meta

SCHEMA_VERSION = 1

SOURCES = (
    source_meta(
        tool="pubchem_compound_cid_properties",
        source_id="pubchem_pubchem_compound",
        record_type="PubchemCompound",
        id_field="id",
        ontology_class="PubchemCompound",
        fields={"id": "id"},
    ),
    source_meta(
        tool="chebi_es_search",
        source_id="chebi_chebi_compound",
        record_type="ChebiCompound",
        id_field="id",
        ontology_class="ChebiCompound",
        fields={"id": "id"},
    ),
    source_meta(
        tool="chembl_molecules_molecule_by_id",
        source_id="chembl_molecules_ch_embl_molecule",
        record_type="ChEMBLMolecule",
        id_field="id",
        ontology_class="ChEMBLMolecule",
        fields={"id": "id"},
    ),
    source_meta(
        tool="chembl_bioactivity_target_by_id",
        source_id="chembl_bioactivity_ch_embl_bioactivity",
        record_type="ChEMBLBioactivity",
        id_field="id",
        ontology_class="ChEMBLBioactivity",
        fields={"id": "id"},
    ),
    source_meta(
        tool="cern_opendata_records_search",
        source_id="cern_opendata_cern_open_data_record",
        record_type="CERNOpenDataRecord",
        id_field="id",
        ontology_class="CERNOpenDataRecord",
        fields={"id": "id"},
    ),
)
