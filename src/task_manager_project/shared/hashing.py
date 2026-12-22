import hashlib
import hmac
import os
from abc import abstractmethod
from typing import Protocol


class Hasher(Protocol):
    @abstractmethod
    def hash(self, value: str) -> str: ...

    @abstractmethod
    def verify(self, value: str, hashed: str) -> bool: ...


class Pbkdf2Hasher(Hasher):
    def hash(self, value: str) -> str:
        salt = os.urandom(16)
        key = hashlib.pbkdf2_hmac(
            "sha256", value.encode("utf-8"), salt, 600_000
        )
        return salt.hex() + ":" + key.hex()

    def verify(self, value: str, hashed: str) -> bool:
        salt_hex, key_hex = hashed.split(":")
        salt = bytes.fromhex(salt_hex)
        stored_key = bytes.fromhex(key_hex)
        new_key = hashlib.pbkdf2_hmac(
            "sha256", value.encode("utf-8"), salt, 600_000
        )
        return hmac.compare_digest(new_key, stored_key)
