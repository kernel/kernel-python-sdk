# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["VaultEcEncryptionKey", "Jwk"]


class Jwk(BaseModel):
    """P-256 public key in JWK form."""

    crv: Literal["P-256"]

    kty: Literal["EC"]

    x: str
    """Base64url-encoded x coordinate."""

    y: str
    """Base64url-encoded y coordinate."""


class VaultEcEncryptionKey(BaseModel):
    alg: Literal["ECDH-ES"]
    """JWE key management algorithm."""

    enc: Literal["A256GCM"]
    """JWE content encryption algorithm."""

    jwk: Jwk
    """P-256 public key in JWK form."""

    kid: str
    """Key ID. Set it as the kid protected header of every encrypted_value."""
