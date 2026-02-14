"""UUIDv7 generation utility.

UUIDv7 provides time-ordered UUIDs with better database performance
compared to UUIDv4 while maintaining uniqueness.
"""

import time
import uuid
from typing import Final

# UUIDv7 version and variant bits
_VERSION: Final[int] = 7
_VARIANT: Final[int] = 0b10


def generate_uuidv7() -> uuid.UUID:
    """Generate a UUIDv7.

    UUIDv7 format (RFC 9562):
    - 48 bits: Unix timestamp in milliseconds
    - 12 bits: Random data
    - 4 bits: Version (0111)
    - 2 bits: Variant (10)
    - 62 bits: Random data

    Returns:
        UUID: A time-ordered UUIDv7
    """
    # Get current timestamp in milliseconds
    timestamp_ms = int(time.time() * 1000)

    # Generate random bytes for the rest
    random_bytes = uuid.uuid4().bytes

    # Construct UUIDv7
    # First 48 bits: timestamp
    uuid_int = timestamp_ms << 80

    # Next 12 bits: random
    uuid_int |= (int.from_bytes(random_bytes[6:8], "big") & 0x0FFF) << 68

    # Version bits (4 bits)
    uuid_int |= _VERSION << 64

    # Variant bits (2 bits) + remaining random bits (62 bits)
    uuid_int |= (_VARIANT << 62) | (
        int.from_bytes(random_bytes[8:16], "big") & 0x3FFFFFFFFFFFFFFF
    )

    return uuid.UUID(int=uuid_int)
