# periodica-connector

![GitHub last commit](https://img.shields.io/github/last-commit/Knuckles-Team/periodica-connector)

> MCP connector for Periodica.

## Overview

The connector serves the Periodica API over MCP, one tool per operation, one prefix per upstream. The SDK serves everything over MCP: tools, prompts, skills, ontology resources and the data-source declaration (`connector://resources`).

## Tools

The SDK serves one tool per operation, named `<prefix>_<method>`, one prefix per upstream. The HTTP verb sets the risk class: GET reads, PUT and POST write, DELETE asks for confirmation.

| Tool | What it does |
|---|---|
| `pubchem_compound_cid_properties` | Property table for one or more CIDs |
| `pubchem_compound_name_synonyms` | Synonyms for a compound name |
| `pubchem_compound_name_cids` | CIDs matching a compound name |
| `pubchem_compound_substructure_cids` | Substructure search by SMILES |
| `pubchem_compound_fastsubstructure_cids` | Fast substructure search by SMILES |
| `chebi_es_search` | Search ChEBI by term |
| `chebi_compound_by_id` | ChEBI compound by id |
| `chebi_ontology_children` | Children of a ChEBI ontology term |
| `chebi_sources_list` | ChEBI data sources |
| `chembl_molecules_molecule_by_id` | ChEMBL molecule by id |
| `chembl_molecules_molecule_search` | Search ChEMBL molecules |
| `chembl_bioactivity_target_by_id` | ChEMBL target by id |
| `chembl_bioactivity_target_search` | Search ChEMBL targets |
| `chembl_bioactivity_assay_by_id` | ChEMBL assay by id |
| `chembl_bioactivity_activity_by_id` | ChEMBL activity by id |
| `chembl_bioactivity_activity_search` | Search ChEMBL activities |
| `cern_opendata_records_search` | Search CERN Open Data portal records (InvenioRDM records API) |
| `cern_opendata_record_by_id` | One CERN Open Data record by id (InvenioRDM records API) |

## Data sources

Declared in `periodica_connector/connector_sources.py` and served as `connector://resources`.

| Source | Tool | Record type |
|---|---|---|
| `pubchem_pubchem_compound` | `pubchem_compound_cid_properties` | `PubchemCompound` |
| `chebi_chebi_compound` | `chebi_es_search` | `ChebiCompound` |
| `chembl_molecules_ch_embl_molecule` | `chembl_molecules_molecule_by_id` | `ChEMBLMolecule` |
| `chembl_bioactivity_ch_embl_bioactivity` | `chembl_bioactivity_target_by_id` | `ChEMBLBioactivity` |
| `cern_opendata_cern_open_data_record` | `cern_opendata_records_search` | `CERNOpenDataRecord` |

## Installation

The connector is not on a package index yet, so install it from the repository.

```bash
pip install "periodica-connector @ git+https://github.com/Knuckles-Team/periodica-connector"
periodica-connector --transport stdio
```

For HTTP, `periodica-connector --transport streamable-http --host 0.0.0.0 --port 8000`. The connector is also published as a container image by the shared release pipeline.

## Configuration

| Variable | Kind | Meaning |
|---|---|---|
| `PERIODICA_PUBCHEM_BASE_URL` | Endpoint | The pubchem API base URL. |
| `PERIODICA_CHEBI_BASE_URL` | Endpoint | The chebi API base URL. |
| `PERIODICA_CHEMBL_BASE_URL` | Endpoint | The chembl_molecules API base URL. |
| `PERIODICA_CHEMBL_BASE_URL` | Endpoint | The chembl_bioactivity API base URL. |
| `PERIODICA_CERN_BASE_URL` | Endpoint | The cern_opendata API base URL. |

Transport, auth, TLS profile, retries and credential rotation are SDK components; see the scion-sdk documentation for the inherited `SCION_*` and `MCP_*` variables.

## Specifications

Every behavior is a row in `specs/periodica-connector/` with a bound test (`specs/README.md` indexes the specs). Status is computed, never written. `specs/periodica-connector/research.md` ends with a `Reviewer:` line that reads `pending` until a different agent has run the `spec-red-team` skill.

## Development

```bash
uv sync --all-extras
uv run pytest
uvx pre-commit run --all-files
```

`AGENTS.md` holds the contributor guidance, the spec-driven flow and the release steps (bump first, tag last).

## License

MIT. See `LICENSE`.
