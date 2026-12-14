"""The Periodica API operations, generated from the connector brief.

The SDK serves one MCP tool per public method, one prefix per upstream. The HTTP
verb in each docstring sets the tool's risk class: GET is read-only, PUT and POST
write, DELETE is destructive and asks the caller to confirm.
"""

from typing import Any

import httpx
from scion_sdk.exceptions import RefusalError


def _compact(values: dict[str, Any]) -> dict[str, Any]:
    """The arguments the caller set; an unset optional argument is not sent."""
    return {key: value for key, value in values.items() if value is not None}


def _result(response: Any) -> dict[str, Any]:
    """The decoded body, or an empty object for a reply with no body."""
    return response.json() if getattr(response, "content", b"") else {}


def _send(call: Any, *args: Any, **kwargs: Any) -> dict[str, Any]:
    """One request: transport failures and error replies become the typed refusals."""
    try:
        response = call(*args, **kwargs)
    except httpx.TimeoutException:
        raise RefusalError("TIMEOUT", "the call exceeded its bound") from None
    except httpx.RequestError:
        raise RefusalError(
            "UPSTREAM_UNAVAILABLE", "the upstream is unreachable"
        ) from None
    if response.status_code == 429:
        raise RefusalError("RATE_LIMITED", "the upstream rate limited the call")
    if response.status_code in (401, 403):
        raise RefusalError("AUTH_FAILED", "the upstream refused the credential")
    if response.status_code == 404:
        raise RefusalError("NOT_FOUND", "no record has the id")
    if response.status_code in (400, 422):
        raise RefusalError("INVALID_ARGUMENT", "the upstream refused the arguments")
    return _result(response)


def _require_id(value: Any, name: str = "id") -> None:
    """Refuse an empty path argument with the code `connector_contracts.py` declares, before any request."""
    if value is None or value == "":
        raise RefusalError("NOT_FOUND", f"the {name} is empty, so no record has it")


class PubchemApi:
    """One method per Periodica Pubchem API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def compound_cid_properties(self, cid: str, properties: str) -> dict[str, Any]:
        """GET /rest/pug/compound/cid/{cid}/property/{properties}/JSON: Property table for one or more CIDs."""
        _require_id(cid, "cid")
        _require_id(properties, "properties")
        return _send(
            self._http.get,
            f"/rest/pug/compound/cid/{cid}/property/{properties}/JSON",
        )

    def compound_name_synonyms(self, name: str) -> dict[str, Any]:
        """GET /rest/pug/compound/name/{name}/synonyms/JSON: Synonyms for a compound name."""
        _require_id(name, "name")
        return _send(
            self._http.get,
            f"/rest/pug/compound/name/{name}/synonyms/JSON",
        )

    def compound_name_cids(self, name: str) -> dict[str, Any]:
        """GET /rest/pug/compound/name/{name}/cids/JSON: CIDs matching a compound name."""
        _require_id(name, "name")
        return _send(
            self._http.get,
            f"/rest/pug/compound/name/{name}/cids/JSON",
        )

    def compound_substructure_cids(self, smiles: str) -> dict[str, Any]:
        """GET /rest/pug/compound/substructure/{smiles}/cids/JSON: Substructure search by SMILES."""
        _require_id(smiles, "smiles")
        return _send(
            self._http.get,
            f"/rest/pug/compound/substructure/{smiles}/cids/JSON",
        )

    def compound_fastsubstructure_cids(self, smiles: str) -> dict[str, Any]:
        """GET /rest/pug/compound/fastsubstructure/{smiles}/cids/JSON: Fast substructure search by SMILES."""
        _require_id(smiles, "smiles")
        return _send(
            self._http.get,
            f"/rest/pug/compound/fastsubstructure/{smiles}/cids/JSON",
        )


class ChebiApi:
    """One method per Periodica Chebi API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def es_search(
        self, term: str | None = None, page: str | None = None, size: str | None = None
    ) -> dict[str, Any]:
        """GET /es_search/: Search ChEBI by term."""
        return _send(
            self._http.get,
            "/es_search/",
            params=_compact({"term": term, "page": page, "size": size}),
        )

    def compound_by_id(self, chebi_id: str) -> dict[str, Any]:
        """GET /compound/{chebi_id}/: ChEBI compound by id."""
        _require_id(chebi_id, "chebi_id")
        return _send(
            self._http.get,
            f"/compound/{chebi_id}/",
        )

    def ontology_children(self, chebi_id: str) -> dict[str, Any]:
        """GET /ontology/children/{chebi_id}/: Children of a ChEBI ontology term."""
        _require_id(chebi_id, "chebi_id")
        return _send(
            self._http.get,
            f"/ontology/children/{chebi_id}/",
        )

    def sources_list(self) -> dict[str, Any]:
        """GET /sources_list: ChEBI data sources."""
        return _send(
            self._http.get,
            "/sources_list",
        )


class ChemblMoleculesApi:
    """One method per Periodica Chembl Molecules API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def molecule_by_id(self, molecule_id: str) -> dict[str, Any]:
        """GET /molecule/{ID}: ChEMBL molecule by id."""
        _require_id(molecule_id, "molecule_id")
        return _send(
            self._http.get,
            f"/molecule/{molecule_id}",
        )

    def molecule_search(self, q: str | None = None) -> dict[str, Any]:
        """GET /molecule/search: Search ChEMBL molecules."""
        return _send(
            self._http.get,
            "/molecule/search",
            params=_compact({"q": q}),
        )


class ChemblBioactivityApi:
    """One method per Periodica Chembl Bioactivity API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def target_by_id(self, target_id: str) -> dict[str, Any]:
        """GET /target/{ID}: ChEMBL target by id."""
        _require_id(target_id, "target_id")
        return _send(
            self._http.get,
            f"/target/{target_id}",
        )

    def target_search(self, q: str | None = None) -> dict[str, Any]:
        """GET /target/search: Search ChEMBL targets."""
        return _send(
            self._http.get,
            "/target/search",
            params=_compact({"q": q}),
        )

    def assay_by_id(self, assay_id: str) -> dict[str, Any]:
        """GET /assay/{ID}: ChEMBL assay by id."""
        _require_id(assay_id, "assay_id")
        return _send(
            self._http.get,
            f"/assay/{assay_id}",
        )

    def activity_by_id(self, activity_id: str) -> dict[str, Any]:
        """GET /activity/{ID}: ChEMBL activity by id."""
        _require_id(activity_id, "activity_id")
        return _send(
            self._http.get,
            f"/activity/{activity_id}",
        )

    def activity_search(self, q: str | None = None) -> dict[str, Any]:
        """GET /activity/search: Search ChEMBL activities."""
        return _send(
            self._http.get,
            "/activity/search",
            params=_compact({"q": q}),
        )


class CernOpendataApi:
    """One method per Periodica Cern Opendata API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def records_search(
        self, q: str | None = None, size: str | None = None, page: str | None = None
    ) -> dict[str, Any]:
        """GET /api/records: Search CERN Open Data portal records (InvenioRDM records API)."""
        return _send(
            self._http.get,
            "/api/records",
            params=_compact({"q": q, "size": size, "page": page}),
        )

    def record_by_id(self, record_id: str) -> dict[str, Any]:
        """GET /api/records/{record_id}: One CERN Open Data record by id (InvenioRDM records API)."""
        _require_id(record_id, "record_id")
        return _send(
            self._http.get,
            f"/api/records/{record_id}",
        )
