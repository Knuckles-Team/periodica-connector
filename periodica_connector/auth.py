"""The place each Periodica upstream client is declared, from SDK components."""

from scion_sdk.auth.declare import NoAuth, client_factory

from .api_client import (
    CernOpendataApi,
    ChebiApi,
    ChemblBioactivityApi,
    ChemblMoleculesApi,
    PubchemApi,
)

# Auth scheme, TLS profile, delegation, retries and credential rotation are SDK
# components. Swap a scheme — `Bearer`, `NoAuth`, `ApiKey`, `Basic`,
# `ClientCredentials`, `RefreshToken` or `SessionLogin` — to match the API.

_pubchem_http = client_factory(
    url_env="PERIODICA_PUBCHEM_BASE_URL",
    auth=NoAuth(),
    tls="pubchem",
    delegation=True,
)

_chebi_http = client_factory(
    url_env="PERIODICA_CHEBI_BASE_URL",
    auth=NoAuth(),
    tls="chebi",
    delegation=True,
)

_chembl_molecules_http = client_factory(
    url_env="PERIODICA_CHEMBL_BASE_URL",
    auth=NoAuth(),
    tls="chembl_molecules",
    delegation=True,
)

_chembl_bioactivity_http = client_factory(
    url_env="PERIODICA_CHEMBL_BASE_URL",
    auth=NoAuth(),
    tls="chembl_bioactivity",
    delegation=True,
)

_cern_opendata_http = client_factory(
    url_env="PERIODICA_CERN_BASE_URL",
    auth=NoAuth(),
    tls="cern_opendata",
    delegation=True,
)


def get_pubchem_client() -> PubchemApi:
    """Return the pubchem client over the SDK-governed HTTP client."""
    return PubchemApi(_pubchem_http())


def get_chebi_client() -> ChebiApi:
    """Return the chebi client over the SDK-governed HTTP client."""
    return ChebiApi(_chebi_http())


def get_chembl_molecules_client() -> ChemblMoleculesApi:
    """Return the chembl_molecules client over the SDK-governed HTTP client."""
    return ChemblMoleculesApi(_chembl_molecules_http())


def get_chembl_bioactivity_client() -> ChemblBioactivityApi:
    """Return the chembl_bioactivity client over the SDK-governed HTTP client."""
    return ChemblBioactivityApi(_chembl_bioactivity_http())


def get_cern_opendata_client() -> CernOpendataApi:
    """Return the cern_opendata client over the SDK-governed HTTP client."""
    return CernOpendataApi(_cern_opendata_http())
