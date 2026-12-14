# CONN-PERIODICA-CONNECTOR — Data model

The records below are the types this connector adds. The row that defines each type is `CONN-PERIODICA-CONNECTOR-R001`; the classes and join properties are declared in the ontology block of `periodica_connector/ontology/periodica.ttl`.

## Record classes

- `PubchemCompound` (Pubchem Compound) rolls up onto `core:ChemicalEntityTerm`, `core:Concept`.
  - Source `pubchem_pubchem_compound` read by `pubchem_compound_cid_properties`; the id is `id`; fields: `id` from `id`.
- `ChebiCompound` (Chebi Compound) rolls up onto `core:ChemicalEntityTerm`, `core:Concept`.
  - Source `chebi_chebi_compound` read by `chebi_es_search`; the id is `id`; fields: `id` from `id`.
- `ChEMBLMolecule` (Ch EMBLMolecule) rolls up onto `core:ChemicalEntityTerm`, `core:Concept`.
  - Source `chembl_molecules_ch_embl_molecule` read by `chembl_molecules_molecule_by_id`; the id is `id`; fields: `id` from `id`.
- `ChEMBLBioactivity` (Ch EMBLBioactivity) rolls up onto `core:Metric`, `core:Concept`.
  - Source `chembl_bioactivity_ch_embl_bioactivity` read by `chembl_bioactivity_target_by_id`; the id is `id`; fields: `id` from `id`.
- `CERNOpenDataRecord` (CERNOpen Data Record) rolls up onto `core:Dataset`, `core:Concept`.
  - Source `cern_opendata_cern_open_data_record` read by `cern_opendata_records_search`; the id is `id`; fields: `id` from `id`.

## Ontology

Join properties the ontology declares:

- `measuredAgainstEntity` joins `ChEMBLBioactivity` onto the core class `ScientificEntity`.
- `identityGroupMember` joins `PubchemCompound` onto the core class `IdentityGroup`.
- `synthesizedByOrganism` joins `ChEMBLMolecule` onto the core class `Organism`.
- `mineralAnalogue` joins `PubchemCompound` onto the core class `ChemicalEntityTerm`.
- `chebiAnalogue` joins `ChebiCompound` onto the core class `ChemicalEntityTerm`.
- `publishesDataset` joins `CERNOpenDataRecord` onto the core class `Dataset`.
- `expressedAsMetric` joins `ChEMBLBioactivity` onto the core class `Metric`.
