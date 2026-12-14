# CONN-PERIODICA-CONNECTOR — Periodica connector

Owner: periodica-connector.

## Outcome

The Periodica connector serves one MCP tool per brief operation and states the fleet joins.

## Scope

In scope: the operations, source mappings, prompts, skills, ontology and fleet joins of Periodica.
Out of scope: server start, tests of SDK behavior, version files, container files and gates (the SDK and pipelines own them).

## Why a new spec

No spec in this repository owns the Periodica operations.

## User Scenarios & Testing

### User Story 1 - Call a tool (Priority: P1)

An operator calls a served Periodica tool.

**Acceptance Scenarios**:

1. **Given** a valid call, **When** the tool runs, **Then** the tool sends its one request through the sdk client and returns the decoded body.

### User Story 2 - Every refusal is declared and produced (Priority: P1)

A caller makes the call the row refuses: when a caller invokes a tool and the call fails: an empty id, a refused argument, a refused credential, a rate limit, a timeout or an unreachable upstream.

**Acceptance Scenarios**:

1. **Given** that call, **When** the tool runs, **Then** The call refuses with the typed code the contracts declare, never as a swallowed result or a raw exception.

### Edge Cases

- An empty id refuses before any request is sent.
- A provider error reaches the caller as the SDK error, never as a swallowed result.

## Assumptions

- The Periodica upstreams stay reachable at the configured base URLs.
- The SDK keeps owning transport, authentication, TLS and retries.
- The operations are the brief's real ones; extending them extends the rows in the same change.

## Cross-connector use cases

The Periodica record classes join with the classes other fleet connectors serve
through the identities below. Each competency question joins this connector's classes
with the classes served by at least two other fleet connectors.

### CQ-1 Which periodica compounds are the ligands that fieldguide proteins bind, and which concordance identities resolve those proteins?

- Join keys: ChEMBL target id to UniProt accession; InChIKey and CAS to concordance QID
- OWL: ChEMBLBioactivity measuredAgainstEntity core:ScientificEntity; PubchemCompound identityGroupMember core:IdentityGroup
- SHACL: every bioactivity row names a target entity; every catalogued compound carries an identity group
- UQL: SELECT ?a ?t WHERE { ?a a pe:ChEMBLBioactivity ; pe:measuredAgainstEntity ?t }

The join properties the ontology declares for this question:

- `:measuredAgainstEntity` joins `:ChEMBLBioactivity` onto the declared core class `core:ScientificEntity`.
- `:identityGroupMember` joins `:PubchemCompound` onto the declared core class `core:IdentityGroup`.

### CQ-2 Which periodica compounds are the natural products that fieldguide organisms synthesize, and which stratigraph minerals share their chemistry?

- Join keys: ChEMBL molecule to taxon via natural product annotation; mineral analogue via concordance
- OWL: ChEMBLMolecule synthesizedByOrganism core:Organism; PubchemCompound mineralAnalogue core:ChemicalEntityTerm; ChebiCompound chebiAnalogue core:ChemicalEntityTerm
- SHACL: every natural product names its source organism or records the absence
- UQL: SELECT ?m ?o WHERE { ?m a pe:ChEMBLMolecule ; pe:synthesizedByOrganism ?o }

The join properties the ontology declares for this question:

- `:synthesizedByOrganism` joins `:ChEMBLMolecule` onto the declared core class `core:Organism`.
- `:mineralAnalogue` joins `:PubchemCompound` onto the declared core class `core:ChemicalEntityTerm`.
- `:chebiAnalogue` joins `:ChebiCompound` onto the declared core class `core:ChemicalEntityTerm`.

### CQ-3 Which periodica datasets carry the measurements that concordance identifies and theorema enumerates?

- Join keys: CERN record id to QID; dataset constants to OEIS sequences
- OWL: CERNOpenDataRecord publishesDataset core:Dataset; ChEMBLBioactivity expressedAsMetric core:Metric
- SHACL: every CERN record is published as a dataset; every bioactivity value carries a unit
- UQL: SELECT ?r WHERE { ?r a pe:CERNOpenDataRecord ; pe:publishesDataset ?d }

The join properties the ontology declares for this question:

- `:publishesDataset` joins `:CERNOpenDataRecord` onto the declared core class `core:Dataset`.
- `:expressedAsMetric` joins `:ChEMBLBioactivity` onto the declared core class `core:Metric`.
