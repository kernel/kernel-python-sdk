# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Iterable
from datetime import datetime
from typing_extensions import Literal, Required, Annotated, TypeAlias, TypedDict

from ..._types import SequenceNotStr
from ..._utils import PropertyInfo
from .vault_fill_field_param import VaultFillFieldParam
from .vault_webmcp_binding_param import VaultWebmcpBindingParam
from .vault_checkout_context_param import VaultCheckoutContextParam

__all__ = [
    "ItemPerformOperationParams",
    "AuthorizeVaultItemOperationRequest",
    "RestartVerificationVaultItemOperationRequest",
    "ConfirmTransactionVaultItemOperationRequest",
    "CollectVaultItemOperationRequest",
    "PrepareCheckoutVaultItemOperationRequest",
    "FillVaultItemOperationRequest",
    "ArmPasskeyVaultItemOperationRequest",
    "RegisterPasskeyVaultItemOperationRequest",
    "DisarmPasskeyVaultItemOperationRequest",
    "OnePasswordRequestAccessVaultItemOperationRequest",
    "OnePasswordPollAccessVaultItemOperationRequest",
    "OnePasswordFillVaultItemOperationRequest",
    "OnePasswordRecoverVaultItemOperationRequest",
    "OnePasswordDisconnectVaultItemOperationRequest",
    "OnePasswordUpdateAccessTokenVaultItemOperationRequest",
    "UpdateAccessTokenVaultItemOperationRequest",
    "WebmcpInvokeVaultItemOperationRequest",
    "AddPaymentMethodVaultItemOperationRequest",
    "RemovePaymentMethodVaultItemOperationRequest",
    "LinkBalanceSetupVaultItemOperationRequest",
]


class AuthorizeVaultItemOperationRequest(TypedDict, total=False):
    id_or_name: Required[str]

    type: Required[Literal["authorize"]]

    browser_id: str
    """Browser session ID, not a reusable browser name.

    The browser must have this vault attached.
    """

    page_url: str
    """Exact current top-level URL of the final checkout page open in browser_id."""


class RestartVerificationVaultItemOperationRequest(TypedDict, total=False):
    id_or_name: Required[str]

    type: Required[Literal["restart_verification"]]


class ConfirmTransactionVaultItemOperationRequest(TypedDict, total=False):
    id_or_name: Required[str]

    amount: Required[int]
    """Actual transaction amount in minor units, no greater than the approved limit."""

    currency: Required[str]
    """
    Must match the approved purchase currency (case-insensitive ISO 4217 code,
    normalized to uppercase).
    """

    occurred_at: Required[Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]]
    """Time the merchant outcome was observed."""

    status: Required[Literal["APPROVED", "DECLINED", "PENDING", "ERROR", "CANCELLED"]]

    transaction_type: Required[
        Literal["PURCHASE", "AUTHORIZATION", "CAPTURE", "REFUND", "REVERSAL", "VERIFICATION", "CHARGEBACK", "FRAUD"]
    ]

    type: Required[Literal["confirm_transaction"]]

    failure_code: str
    """
    Why the purchase did not succeed, for any other outcome, such as 3ds_challenge,
    captcha, login_required, timeout or site_error. payment_declined goes only with
    DECLINED, which takes no other code. Shop Pay reports it to Shop Pay; Kernel
    cards store it with the purchase without reporting it.
    """

    order_id: str
    """The merchant's order number, for an APPROVED outcome.

    Shop Pay reports it to Shop Pay; Kernel cards store it with the purchase without
    reporting it.
    """

    order_url: str
    """The merchant's https order page, for an APPROVED outcome.

    Shop Pay reports it to Shop Pay; Kernel cards store it with the purchase without
    reporting it.
    """


class CollectVaultItemOperationRequest(TypedDict, total=False):
    id_or_name: Required[str]

    type: Required[Literal["collect"]]


class PrepareCheckoutVaultItemOperationRequest(TypedDict, total=False):
    id_or_name: Required[str]

    checkout: Required[VaultCheckoutContextParam]
    """
    Required when preparing an unused AgentCard card for a supported checkout
    processor. Consent is bound to this browser and declared merchant origin, not a
    tab. Wait for the item's ready_to_submit status before native Pay and submit
    within its readiness deadline. Unused preparations expire automatically; every
    preparation is single-use, including after failure or expiry.
    """

    type: Required[Literal["prepare_checkout"]]


class FillVaultItemOperationRequest(TypedDict, total=False):
    id_or_name: Required[str]

    browser_id: Required[str]
    """Browser session ID, not a reusable browser name."""

    type: Required[Literal["fill"]]

    fields: Iterable[VaultFillFieldParam]
    """
    Field bindings, when the item's advertised fill operation requires them. Each
    selector is searched in the main frame and all descendant frames and must
    resolve to exactly one editable input or select, matched directly or through a
    containing element; zero or multiple candidates fail, and no two bindings may
    resolve to the same element. Select elements match an option by value, not
    label. All bindings are validated before any write, then filled in request
    order, stopping at the first failure. If the page navigates or a target
    disappears, fill stops rather than choosing another page or element.
    """

    page_url: str
    """Exact current top-level page URL, including path, query, and fragment.

    Must match exactly one open page in the browser; zero or multiple matches fail.
    No prefix or glob matching. When an item allows omitting it, the browser must
    have exactly one open page.
    """

    timeout_ms: int
    """Ignored.

    Fill sets no operation deadline; typing pace adapts to the length of the values
    instead. Accepted for compatibility.
    """


class ArmPasskeyVaultItemOperationRequest(TypedDict, total=False):
    id_or_name: Required[str]

    browser_id: Required[str]
    """Browser session ID, not a reusable browser name."""

    type: Required[Literal["arm_passkey"]]

    field: str
    """Passkey field to arm.

    Required when more than one passkey field holds a passkey.
    """


class RegisterPasskeyVaultItemOperationRequest(TypedDict, total=False):
    id_or_name: Required[str]

    browser_id: Required[str]
    """Browser session ID, not a reusable browser name."""

    type: Required[Literal["register_passkey"]]

    field: str
    """Empty passkey field to store the new passkey in.

    Required when more than one passkey field is empty.
    """


class DisarmPasskeyVaultItemOperationRequest(TypedDict, total=False):
    id_or_name: Required[str]

    browser_id: Required[str]
    """Browser session ID, not a reusable browser name."""

    type: Required[Literal["disarm_passkey"]]

    field: str
    """Limit disarming to one passkey field.

    Omit to disarm every passkey field of the item.
    """


class OnePasswordRequestAccessVaultItemOperationRequest(TypedDict, total=False):
    id_or_name: Required[str]

    type: Required[Literal["1pw_create_access_request"]]

    goal: str

    keywords: SequenceNotStr[str]

    reason: str


class OnePasswordPollAccessVaultItemOperationRequest(TypedDict, total=False):
    id_or_name: Required[str]

    type: Required[Literal["1pw_access_request_status"]]

    timeout_seconds: int
    """How long to keep checking on the schedule.

    The call still waits for its first scheduled check, at most 20 seconds, when
    that comes later.
    """


class OnePasswordFillVaultItemOperationRequest(TypedDict, total=False):
    id_or_name: Required[str]

    browser_id: Required[str]
    """Browser session ID, not a reusable browser name."""

    page_url: Required[str]
    """Exact current top-level page URL.

    Must match exactly one open page in the browser unless target_id is supplied.
    """

    type: Required[Literal["1pw_fill"]]

    entry_id: str
    """ID of an approved request entry.

    Required when several entries are approved and the page's origin does not match
    exactly one of them.
    """

    target_id: str
    """CDP target ID of the page to fill, such as tab.target_id from
    playwright.execute.

    Use it when several open pages have page_url. The page's current URL must equal
    page_url. Kernel brings the page to the front of its window before filling.
    """

    timeout_ms: int


class OnePasswordRecoverVaultItemOperationRequest(TypedDict, total=False):
    id_or_name: Required[str]

    type: Required[Literal["1pw_recover"]]


class OnePasswordDisconnectVaultItemOperationRequest(TypedDict, total=False):
    id_or_name: Required[str]

    type: Required[Literal["1pw_disconnect"]]


class OnePasswordUpdateAccessTokenVaultItemOperationRequest(TypedDict, total=False):
    id_or_name: Required[str]

    access_token: Required[str]

    type: Required[Literal["1pw_update_access_token"]]

    access_token_expires_at: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]
    """Optional supplied expiry. Omit to clear the old expiry."""


class UpdateAccessTokenVaultItemOperationRequest(TypedDict, total=False):
    id_or_name: Required[str]

    access_token: Required[str]

    type: Required[Literal["update_access_token"]]


class WebmcpInvokeVaultItemOperationRequest(TypedDict, total=False):
    id_or_name: Required[str]

    bindings: Required[Iterable[VaultWebmcpBindingParam]]

    browser_id: Required[str]
    """Browser session ID, not a reusable browser name."""

    input: Required[Dict[str, object]]
    """Public tool arguments with an existing null slot at each binding path.

    At most 64 KiB after JSON serialization, including substituted values. Never
    include vault values here.
    """

    page_url: Required[str]
    """Exact top-level URL from the discovered tool source (fragment omitted).

    This pins the target page; it does not authorize a destination.
    """

    tool_ref: Required[str]
    """Opaque reference to the exact live WebMCP registration."""

    type: Required[Literal["webmcp_invoke"]]

    timeout_sec: int
    """
    Tool invocation timeout in seconds; preflight and response handling have an
    additional bounded allowance. An indeterminate outcome is not retried.
    """


class AddPaymentMethodVaultItemOperationRequest(TypedDict, total=False):
    id_or_name: Required[str]

    type: Required[Literal["add_payment_method"]]

    enrollment: Literal["hosted", "server"]
    """hosted returns a card_enrollment link for the cardholder.

    server returns a card_ingest URL for the card's issuer to post the card to
    server to server.
    """


class RemovePaymentMethodVaultItemOperationRequest(TypedDict, total=False):
    id_or_name: Required[str]

    payment_method_id: Required[str]
    """ID from the wallet's payment_methods expansion."""

    type: Required[Literal["remove_payment_method"]]


class LinkBalanceSetupVaultItemOperationRequest(TypedDict, total=False):
    id_or_name: Required[str]

    type: Required[Literal["link_balance_setup"]]

    desired_balance_amount: int
    """Balance, in cents, the user should end up with.

    The page prefills the amount to add to reach it and skips adding money when the
    balance already covers it. Whole dollars only. Link refuses links that ask the
    user to add more than $150 at once.
    """

    desired_transaction_limit: int
    """Approval threshold, in cents, to prefill.

    Link skips approval only for spend requests created under its approval policy,
    which Kernel cards do not use yet. Whole dollars, at most $500 because a single
    spend request cannot exceed $500. When set the page always shows the threshold
    step; when omitted it skips it.
    """


ItemPerformOperationParams: TypeAlias = Union[
    AuthorizeVaultItemOperationRequest,
    RestartVerificationVaultItemOperationRequest,
    ConfirmTransactionVaultItemOperationRequest,
    CollectVaultItemOperationRequest,
    PrepareCheckoutVaultItemOperationRequest,
    FillVaultItemOperationRequest,
    ArmPasskeyVaultItemOperationRequest,
    RegisterPasskeyVaultItemOperationRequest,
    DisarmPasskeyVaultItemOperationRequest,
    OnePasswordRequestAccessVaultItemOperationRequest,
    OnePasswordPollAccessVaultItemOperationRequest,
    OnePasswordFillVaultItemOperationRequest,
    OnePasswordRecoverVaultItemOperationRequest,
    OnePasswordDisconnectVaultItemOperationRequest,
    OnePasswordUpdateAccessTokenVaultItemOperationRequest,
    UpdateAccessTokenVaultItemOperationRequest,
    WebmcpInvokeVaultItemOperationRequest,
    AddPaymentMethodVaultItemOperationRequest,
    RemovePaymentMethodVaultItemOperationRequest,
    LinkBalanceSetupVaultItemOperationRequest,
]
