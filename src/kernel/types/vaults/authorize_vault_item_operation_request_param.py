# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

__all__ = ["AuthorizeVaultItemOperationRequestParam"]


class AuthorizeVaultItemOperationRequestParam(TypedDict, total=False):
    """
    Authorize a Link, Kernel, VGS or Shop Pay card using its existing purchase specification. Use only after explicit user approval and when the item advertises authorize; follow the advertised operation's description. For a Link or Shop Pay card, pass browser_id and page_url together while the browser is on the final checkout page: Kernel confirms that checkout is open, sends it to the provider as the merchant, and limits fill to that checkout's origin in any browser with this vault attached. For Link it also chooses how the credential is delivered. Omitting both issues a virtual card that fills any page on the merchant origin. Once approval has been requested, browser_id and page_url are ignored and authorize only re-checks the request. Browser and checkout inspection errors occur before any provider request and can be retried once the browser is on the checkout page. Kernel and VGS cards require browser_id on initial authorization and do not accept page_url: browser_id names the browser that will pay, which must have this vault attached. Authorize does not need card-form fields or selectors. For Kernel cards whose cardholder enters a fresh CVC on an encrypting card form, and for VGS cards whose browser egress chains through its proxy, Kernel tries to route that browser through the card vault's proxy as soon as the card is ready, so when possible authorize and retrieve the card until fill is advertised before opening the payment step, or reload/re-enter the payment step once fill is advertised if it was already open. Other cards, non-chaining VGS browsers, and any card whose early routing fails are routed at their first fill.
    """

    type: Required[Literal["authorize"]]

    browser_id: str
    """Browser session ID, not a reusable browser name.

    The browser must have this vault attached.
    """

    page_url: str
    """Exact current top-level URL of the final checkout page open in browser_id."""
