# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from ..._models import BaseModel
from .credential_vault_field_type import CredentialVaultFieldType

__all__ = ["CredentialVaultFieldDefinition"]


class CredentialVaultFieldDefinition(BaseModel):
    name: str
    """Stable field name used to key values, updates, and browser fills."""

    required: bool
    """Whether a nonempty value is required for readiness and form submission."""

    sensitive: bool
    """Whether the value is omitted from every item response.

    Reserve true for secrets such as passwords, API tokens, and TOTP seeds. Ordinary
    usernames and email addresses should be false so the form can display and
    prefill them.
    """

    type: CredentialVaultFieldType
    """
    Text, email, password, and totp have form inputs; passkey does not and is
    omitted from both Kernel-hosted and customer React forms. Password, totp, and
    passkey must be sensitive. A totp value is an RFC 4648 Base32 generator seed
    (case-insensitive, optional trailing padding), not a current code. Through the
    item API it must be canonical Base32; reject invalid or empty decoded seeds. A
    form takes the authenticator setup key a site shows (spaces and dashes allowed)
    or its otpauth://totp link, accepts 16 to 103 Base32 characters, and requires a
    current code from the user's authenticator app before saving it. Browser fill
    generates an RFC 6238 code at execution time using HMAC-SHA1, 6 digits, and a
    30-second period. Preserve leading zeros; never fill the seed. Custom
    algorithms, digits, and periods are unsupported, and forms reject otpauth links
    that request them or HOTP. A passkey value is a JSON-encoded FIDO Credential
    Exchange Format passkey object with unpadded base64url `credentialId`,
    `userHandle` (at most 64 bytes), and `key` (a PKCS#8 ECDSA P-256 private key), a
    lowercase `rpId` domain, and optional `username` and `userDisplayName`. Other
    CXF members are ignored. Passkeys are never filled into pages; use arm_passkey
    to sign in with one and register_passkey to create one.
    """

    label: Optional[str] = None
    """Optional human-readable display label.

    It is returned as non-secret metadata and never affects value keys, updates, or
    browser fills. Use single-line, trimmed display text without control or
    formatting characters. The server enforces a 128-byte UTF-8 limit.
    """
