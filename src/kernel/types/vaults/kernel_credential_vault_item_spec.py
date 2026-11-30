# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from ..._models import BaseModel
from .credential_vault_field_definition import CredentialVaultFieldDefinition

__all__ = ["KernelCredentialVaultItemSpec"]


class KernelCredentialVaultItemSpec(BaseModel):
    fields: List[CredentialVaultFieldDefinition]
    """
    Ordered field definitions rendered in this order by credential collection forms.
    """

    provider: Literal["kernel"]

    description: Optional[str] = None
    """
    Recognizable site or service name displayed verbatim as the form title, without
    suffixes such as sign-in credentials. Display text only, not an enforced
    destination policy.
    """

    domain: Optional[str] = None
    """
    Hostname of the site this login is for, shown on collection pages and link
    previews. Display text only, not an enforced destination policy.
    """
