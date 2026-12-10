# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from .._models import BaseModel
from .browser_proxy_mode import BrowserProxyMode

__all__ = ["BrowserProxyConfig"]


class BrowserProxyConfig(BaseModel):
    """Browser proxy configuration.

    Provide exactly one of mode, id, or name; an empty object is invalid.
    Set mode to direct for no proxy. Set mode to auto to use Kernel's default stealth proxy for browsers with challenge handling enabled, including stealth browsers, or direct egress otherwise.
    Select id or name to use that proxy. The selected proxy must be in the same project as the browser. Names must match exactly one active proxy; use id for stable references.
    Proxy configuration changes only egress and does not change challenge handling behavior. A browser using mode=direct keeps challenge handling if it was enabled.
    When proxy is omitted on browser creation, stealth browsers use Kernel's default stealth proxy and other browsers use direct egress. When omitted on update, the current configuration is unchanged.
    """

    id: Optional[str] = None
    """Proxy ID."""

    mode: Optional[BrowserProxyMode] = None
    """Proxy egress mode.

    direct forces no proxy. auto uses Kernel's default stealth proxy for browsers
    with challenge handling enabled, including stealth browsers, or direct egress
    otherwise. auto is primarily useful on browser update to restore the browser
    default after selected-proxy egress. default is a deprecated alias of auto: it
    is still accepted in requests, and responses report auto.
    """

    name: Optional[str] = None
    """Proxy name. Must match exactly one active proxy in the project."""
