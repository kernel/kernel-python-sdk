# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing_extensions import Literal, TypeAlias

__all__ = ["ManagedAuthHealthCheckEvidence"]

ManagedAuthHealthCheckEvidence: TypeAlias = Literal[
    "private_user_content", "signed_in_identity", "logout_control", "login_form", "sign_in_control", "none"
]
