# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Union
from typing_extensions import Annotated, TypeAlias

from .._utils import PropertyInfo
from .vault_ec_encryption_key import VaultEcEncryptionKey
from .vault_rsa_encryption_key import VaultRsaEncryptionKey

__all__ = ["VaultEncryptionKey"]

VaultEncryptionKey: TypeAlias = Annotated[
    Union[VaultEcEncryptionKey, VaultRsaEncryptionKey], PropertyInfo(discriminator="alg")
]
