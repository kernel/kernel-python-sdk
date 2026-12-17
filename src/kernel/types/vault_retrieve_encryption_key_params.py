# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, TypedDict

__all__ = ["VaultRetrieveEncryptionKeyParams"]


class VaultRetrieveEncryptionKeyParams(TypedDict, total=False):
    alg: Literal["ECDH-ES", "RSA-OAEP-256"]
    """Request RSA-OAEP-256 for browser-encrypted credential values."""
