# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["VaultHpkeEncryptionKey", "Jwk"]


class Jwk(BaseModel):
    """ML-KEM-768 encapsulation key in the AKP format supported by hpke-js."""

    alg: Literal["ML-KEM-768"]

    kty: Literal["AKP"]

    pub: str
    """Unpadded base64url of the 1184-byte public key."""


class VaultHpkeEncryptionKey(BaseModel):
    """Outside JOSE, use HPKE base mode with ML-KEM-768, HKDF-SHA256 and AES-256-GCM.

    Use a fresh sender per field, empty AAD and UTF-8 info "kernel.vault.credential.hpke-v1." followed by kid. Send hpke-v1.<kid>.<payload> as encrypted_value, where payload is unpadded base64url of the 1088-byte encapsulation followed by the ciphertext including its tag.
    """

    alg: Literal["HPKE-ML-KEM-768"]

    enc: Literal["A256GCM"]

    jwk: Jwk
    """ML-KEM-768 encapsulation key in the AKP format supported by hpke-js."""

    kid: str
    """Vault key ID used in the HPKE envelope and info."""
