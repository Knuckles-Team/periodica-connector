---
name: periodica-operations
skill_type: skill
domain: connector
description: Operate Periodica through its MCP tools. Use when reading or changing Periodica records.
---

# Periodica operations

Read before you change. Ask for approval before any write; delete only after the user confirms.

## Pubchem
- `pubchem_compound_cid_properties`: read. Property table for one or more CIDs.
- `pubchem_compound_name_synonyms`: read. Synonyms for a compound name.
- `pubchem_compound_name_cids`: read. CIDs matching a compound name.
- `pubchem_compound_substructure_cids`: read. Substructure search by SMILES.
- `pubchem_compound_fastsubstructure_cids`: read. Fast substructure search by SMILES.

## Chebi
- `chebi_es_search`: read. Search ChEBI by term.
- `chebi_compound_by_id`: read. ChEBI compound by id.
- `chebi_ontology_children`: read. Children of a ChEBI ontology term.
- `chebi_sources_list`: read. ChEBI data sources.

## Chembl Molecules
- `chembl_molecules_molecule_by_id`: read. ChEMBL molecule by id.
- `chembl_molecules_molecule_search`: read. Search ChEMBL molecules.

## Chembl Bioactivity
- `chembl_bioactivity_target_by_id`: read. ChEMBL target by id.
- `chembl_bioactivity_target_search`: read. Search ChEMBL targets.
- `chembl_bioactivity_assay_by_id`: read. ChEMBL assay by id.
- `chembl_bioactivity_activity_by_id`: read. ChEMBL activity by id.
- `chembl_bioactivity_activity_search`: read. Search ChEMBL activities.

## Cern Opendata
- `cern_opendata_records_search`: read. Search CERN Open Data portal records (InvenioRDM records API).
- `cern_opendata_record_by_id`: read. One CERN Open Data record by id (InvenioRDM records API).
