"""Tests of the Periodica client logic. SDK behavior is tested by the SDK plugin."""

import json

import httpx
import pytest
from scion_sdk.exceptions import RefusalError

from periodica_connector.api_client import (
    CernOpendataApi,
    ChebiApi,
    ChemblBioactivityApi,
    ChemblMoleculesApi,
    PubchemApi,
)
from periodica_connector.connector_contracts import CONTRACTS

BASE = "https://provider.invalid"


def _client(handler):
    """A client over the mock transport: no test opens a socket."""
    return httpx.Client(base_url=BASE, transport=httpx.MockTransport(handler))


# (client class, method, HTTP verb, path as sent, arguments, query, body)
OPERATIONS = (
    (
        PubchemApi,
        "compound_cid_properties",
        "get",
        "/rest/pug/compound/cid/1/property/1/JSON",
        {"cid": "1", "properties": "1"},
        {},
        None,
    ),
    (
        PubchemApi,
        "compound_name_synonyms",
        "get",
        "/rest/pug/compound/name/1/synonyms/JSON",
        {"name": "1"},
        {},
        None,
    ),
    (
        PubchemApi,
        "compound_name_cids",
        "get",
        "/rest/pug/compound/name/1/cids/JSON",
        {"name": "1"},
        {},
        None,
    ),
    (
        PubchemApi,
        "compound_substructure_cids",
        "get",
        "/rest/pug/compound/substructure/1/cids/JSON",
        {"smiles": "1"},
        {},
        None,
    ),
    (
        PubchemApi,
        "compound_fastsubstructure_cids",
        "get",
        "/rest/pug/compound/fastsubstructure/1/cids/JSON",
        {"smiles": "1"},
        {},
        None,
    ),
    (
        ChebiApi,
        "es_search",
        "get",
        "/es_search/",
        {"term": "x", "page": "x", "size": "x"},
        {"term": "x", "page": "x", "size": "x"},
        None,
    ),
    (ChebiApi, "compound_by_id", "get", "/compound/1/", {"chebi_id": "1"}, {}, None),
    (
        ChebiApi,
        "ontology_children",
        "get",
        "/ontology/children/1/",
        {"chebi_id": "1"},
        {},
        None,
    ),
    (ChebiApi, "sources_list", "get", "/sources_list", {}, {}, None),
    (
        ChemblMoleculesApi,
        "molecule_by_id",
        "get",
        "/molecule/1",
        {"molecule_id": "1"},
        {},
        None,
    ),
    (
        ChemblMoleculesApi,
        "molecule_search",
        "get",
        "/molecule/search",
        {"q": "x"},
        {"q": "x"},
        None,
    ),
    (
        ChemblBioactivityApi,
        "target_by_id",
        "get",
        "/target/1",
        {"target_id": "1"},
        {},
        None,
    ),
    (
        ChemblBioactivityApi,
        "target_search",
        "get",
        "/target/search",
        {"q": "x"},
        {"q": "x"},
        None,
    ),
    (
        ChemblBioactivityApi,
        "assay_by_id",
        "get",
        "/assay/1",
        {"assay_id": "1"},
        {},
        None,
    ),
    (
        ChemblBioactivityApi,
        "activity_by_id",
        "get",
        "/activity/1",
        {"activity_id": "1"},
        {},
        None,
    ),
    (
        ChemblBioactivityApi,
        "activity_search",
        "get",
        "/activity/search",
        {"q": "x"},
        {"q": "x"},
        None,
    ),
    (
        CernOpendataApi,
        "records_search",
        "get",
        "/api/records",
        {"q": "x", "size": "x", "page": "x"},
        {"q": "x", "size": "x", "page": "x"},
        None,
    ),
    (
        CernOpendataApi,
        "record_by_id",
        "get",
        "/api/records/1",
        {"record_id": "1"},
        {},
        None,
    ),
)

# (status, refusal code) an error reply maps to
MAPPED = (
    (429, "RATE_LIMITED"),
    (401, "AUTH_FAILED"),
    (403, "AUTH_FAILED"),
    (404, "NOT_FOUND"),
    (400, "INVALID_ARGUMENT"),
    (422, "INVALID_ARGUMENT"),
)

# (failure, refusal code) a transport failure maps to
TRANSPORT = (
    (httpx.TimeoutException, "TIMEOUT"),
    (httpx.ConnectError, "UPSTREAM_UNAVAILABLE"),
)


# spec: CONN-PERIODICA-CONNECTOR-R001
@pytest.mark.spec("CONN-PERIODICA-CONNECTOR-R001")
@pytest.mark.parametrize("case", OPERATIONS)
def test_each_operation_calls_its_endpoint(case):
    client, name, verb, path, args, query, body = case
    calls = []

    def handler(request):
        calls.append(request)
        return httpx.Response(200, json={"id": "1"})

    getattr(client(_client(handler)), name)(**args)
    (request,) = calls
    assert request.method == verb.upper()
    assert request.url.path == path
    assert dict(request.url.params) == query
    if body is None:
        assert request.content == b""
    else:
        assert json.loads(request.content) == body


# spec: CONN-PERIODICA-CONNECTOR-R002
@pytest.mark.spec("CONN-PERIODICA-CONNECTOR-R002")
@pytest.mark.parametrize("status,code", MAPPED)
def test_an_error_reply_refuses_with_its_typed_code(status, code):
    _, name, _, _, args, _, _ = OPERATIONS[0]

    def handler(request):
        return httpx.Response(status, json={"error": "the provider refused the call"})

    client = PubchemApi(_client(handler))
    with pytest.raises(RefusalError) as error:
        getattr(client, name)(**args)
    assert error.value.reason == code


# spec: CONN-PERIODICA-CONNECTOR-R002
@pytest.mark.spec("CONN-PERIODICA-CONNECTOR-R002")
@pytest.mark.parametrize("failure,code", TRANSPORT)
def test_a_transport_failure_refuses_with_its_typed_code(failure, code):
    _, name, _, _, args, _, _ = OPERATIONS[0]

    def handler(request):
        raise failure("the provider never answered")

    client = PubchemApi(_client(handler))
    with pytest.raises(RefusalError) as error:
        getattr(client, name)(**args)
    assert error.value.reason == code


# spec: CONN-PERIODICA-CONNECTOR-R002
@pytest.mark.spec("CONN-PERIODICA-CONNECTOR-R002")
def test_every_contract_step_declares_its_refusals():
    for contract in CONTRACTS:
        for step in contract.steps:
            assert step.refusals, f"{contract.task}: {step.tool} declares no refusal"


# (client class, method, arguments with the path argument empty)
GUARDED = (
    (PubchemApi, "compound_cid_properties", {"cid": "", "properties": ""}),
    (PubchemApi, "compound_name_synonyms", {"name": ""}),
    (PubchemApi, "compound_name_cids", {"name": ""}),
    (PubchemApi, "compound_substructure_cids", {"smiles": ""}),
    (PubchemApi, "compound_fastsubstructure_cids", {"smiles": ""}),
    (ChebiApi, "compound_by_id", {"chebi_id": ""}),
    (ChebiApi, "ontology_children", {"chebi_id": ""}),
    (ChemblMoleculesApi, "molecule_by_id", {"molecule_id": ""}),
    (ChemblBioactivityApi, "target_by_id", {"target_id": ""}),
    (ChemblBioactivityApi, "assay_by_id", {"assay_id": ""}),
    (ChemblBioactivityApi, "activity_by_id", {"activity_id": ""}),
    (CernOpendataApi, "record_by_id", {"record_id": ""}),
)


# spec: CONN-PERIODICA-CONNECTOR-R002
@pytest.mark.spec("CONN-PERIODICA-CONNECTOR-R002")
@pytest.mark.parametrize("case", GUARDED)
def test_an_empty_id_refuses_with_not_found(case):
    client, name, args = case
    declared = {
        refusal.code
        for contract in CONTRACTS
        for step in contract.steps
        for refusal in step.refusals
    }
    assert "NOT_FOUND" in declared
    calls = []

    def handler(request):
        calls.append(request)
        return httpx.Response(200, json={"id": "1"})

    with pytest.raises(RefusalError) as error:
        getattr(client(_client(handler)), name)(**args)
    assert error.value.reason == "NOT_FOUND"
    assert calls == []
