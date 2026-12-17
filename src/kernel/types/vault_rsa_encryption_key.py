# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["VaultRsaEncryptionKey", "Jwk"]


class Jwk(BaseModel):
    """RSA public key in JWK form."""

    e: str
    """Base64url-encoded public exponent."""

    kty: Literal["RSA"]

    n: str
    """Base64url-encoded modulus."""


class VaultRsaEncryptionKey(BaseModel):
    alg: Literal["RSA-OAEP-256"]
    """JWE key management algorithm."""

    enc: Literal["A256GCM"]
    """JWE content encryption algorithm."""

    jwk: Jwk
    """RSA public key in JWK form."""

    kid: str
    """Key ID. Set it as the kid protected header of every encrypted_value."""
