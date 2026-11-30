# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable
from typing_extensions import Literal, Required, TypedDict

from .credential_vault_field_input_param import CredentialVaultFieldInputParam

__all__ = ["KernelCredentialVaultItemSpecInputParam"]


class KernelCredentialVaultItemSpecInputParam(TypedDict, total=False):
    """Credential fields are for login and other non-payment credentials.

    Do not store, collect, or fill credit card data in credential items. Use wallet, payment_request and card item types for credit cards and payment checkout instead. Field order is preserved in the user-facing collection form, so list fields in the same top-to-bottom order as the website.
    """

    fields: Required[Iterable[CredentialVaultFieldInputParam]]
    """Ordered field definitions.

    Use the website's top-to-bottom field order; the collection form renders this
    order unchanged.
    """

    provider: Required[Literal["kernel"]]

    description: str
    """
    The site's recognizable display name, used verbatim as the user-facing form
    title (for example, Hacker News). Use only the site or service name; do not
    append sign-in, login, credentials, or task instructions. This is display text,
    not an enforced destination policy. At most 16 KiB in UTF-8 bytes.
    """

    domain: str
    """
    Hostname of the site this login is for, such as rippling.com, without a scheme
    or path. Collection pages and link previews show the site's icon and domain.
    Setting it also puts the domain in the collection link's query string
    (/collect?d=<domain>#token=...), where anyone with the link can read it without
    the token. Display text only, not an enforced destination policy.
    """
