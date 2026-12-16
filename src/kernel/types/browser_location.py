# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from .._models import BaseModel
from .browser_location_source import BrowserLocationSource

__all__ = ["BrowserLocation"]


class BrowserLocation(BaseModel):
    locale: str
    """Effective canonical BCP 47 formatting locale selected for the browser session."""

    locale_source: BrowserLocationSource
    """Source of the selected timezone or locale.

    `override` is set on the session, `proxy` comes from the proxy's configured
    geography, and `default` comes from the browser region.
    """

    timezone: str
    """Effective IANA timezone selected for the browser session."""

    timezone_source: BrowserLocationSource
    """Source of the selected timezone or locale.

    `override` is set on the session, `proxy` comes from the proxy's configured
    geography, and `default` comes from the browser region.
    """
