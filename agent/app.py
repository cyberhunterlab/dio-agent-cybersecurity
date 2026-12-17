import hashlib
import hmac
import secrets
import sqlite3

_HASH_ALGORITHM = "pbkdf2_sha256"
_HASH_ITERATIONS = 600_000
_MIN_HASH_ITERATIONS = 100_000
_MAX_HASH_ITERATIONS = 1_000_000
_SALT_BYTES = 16


def hash_password(password):
    """Return a salted PBKDF2-SHA256 hash for storing in users.password_hash."""
    if not isinstance(password, str):
        raise TypeError("password must be a string")

    salt = secrets.token_bytes(_SALT_BYTES)
    digest = hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"), salt, _HASH_ITERATIONS
    )
    return f"{_HASH_ALGORITHM}${_HASH_ITERATIONS}${salt.hex()}${digest.hex()}"


def _verify_password(password, encoded_hash):
    if not isinstance(password, str) or not isinstance(encoded_hash, str):
        return False

    try:
        algorithm, iterations_text, salt_hex, digest_hex = encoded_hash.split("$")
        iterations = int(iterations_text)
        salt = bytes.fromhex(salt_hex)
        expected_digest = bytes.fromhex(digest_hex)
    except (TypeError, ValueError):
        return False

    if (
        algorithm != _HASH_ALGORITHM
        or not _MIN_HASH_ITERATIONS <= iterations <= _MAX_HASH_ITERATIONS
        or len(salt) < _SALT_BYTES
        or len(expected_digest) != hashlib.sha256().digest_size
    ):
        return False

    actual_digest = hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"), salt, iterations
    )
    return hmac.compare_digest(actual_digest, expected_digest)


def login(username, password):
    """Return the authenticated username, or None when credentials are invalid.

    The users table must contain username and password_hash columns. Store
    password_hash values produced by hash_password(), never plaintext passwords.
    """
    if not isinstance(username, str) or not isinstance(password, str):
        return None

    conn = sqlite3.connect("users.db")
    try:
        row = conn.execute(
            "SELECT username, password_hash FROM users WHERE username = ?",
            (username,),
        ).fetchone()
    finally:
        conn.close()

    if row is None or not _verify_password(password, row[1]):
        return None

    return row[0]
