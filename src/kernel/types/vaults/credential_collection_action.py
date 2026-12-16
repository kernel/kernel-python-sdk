# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from datetime import datetime
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["CredentialCollectionAction"]


class CredentialCollectionAction(BaseModel):
    """
    One schema-derived form for the item, available in ready or pending_collection
    state. Render every form-supported field as editable; omit passkey
    fields and preserve their stored values. Prefill non-sensitive values,
    and allow existing sensitive values to be preserved or replaced without ever
    revealing them. No field subsets or per-request form configuration exist.
    Validate required fields against the resulting values, including preserved
    secrets. Submit changed values only, using the version used to render the form.
    A totp field shows whether a seed is stored and accepts a new authenticator secret;
    leaving it blank keeps the stored seed. Before a totp value is submitted, the form
    shows the current code and the user confirms the code their authenticator app shows;
    Kernel-hosted submission verifies that code server-side against the current or an
    adjacent 30-second window and stores nothing if it doesn't match. Scoped hosted submission rejects passkey
    edits; those writes require the ordinary authenticated item API. Customer forms
    likewise omit passkeys from their payloads.
    Save edits atomically. A successful hosted submission increments the version,
    marks ready, and consumes the session; an empty edit may complete collection
    while preserving values. A customer form uses PATCH for changed values and
    does not send an empty PATCH when nothing changed.
    Kernel-hosted bearer sessions require no Kernel account and are bound to the
    item version. Expired, superseded, consumed, or deleted-item sessions cannot
    submit. Authenticated item GET renews expired active sessions for ready or pending items; pending
    items always receive an action. A ready item with no active session omits the
    action until collect is invoked. Concurrent renewals return the same link.
    Renewal changes neither values nor item version. An expired link cannot renew
    itself. The hosted form handles its collection protocol; callers only open
    the returned URL and do not extract or submit its token through the public API.
    For customer-hosted forms, use @onkernel/vault-react and an authenticated
    customer backend calling the ordinary item GET/PATCH API. Kernel does not
    store customer collection URLs or authenticate the customer's end users.
    Treat URLs and submitted values as secrets and exclude them from logs,
    traces, and errors.
    """

    expires_at: datetime
    """Expiry of the Kernel-hosted collection link (30 minutes after issuance)."""

    name: Literal["collect"]

    url: str
    """Time-scoped hosted form URL (vault.kernel.sh in production).

    Open this URL as returned; treat it as a secret.
    """
