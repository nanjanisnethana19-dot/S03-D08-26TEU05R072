"""
Functions for mobile verification, OTP handling and password validation.
"""

import hashlib
import random
from pathlib import Path


def load_account(file_path):
    """Read the account information from theatre.txt."""
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"Account file not found: {path}")

    account = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if "=" in line:
            key, value = line.split("=", 1)
            account[key.strip()] = value.strip()

    if "mobile" not in account or "password_hash" not in account:
        raise ValueError("theatre.txt must contain mobile and password_hash.")
    return account


def save_account(file_path, account):
    """Save account information to theatre.txt."""
    path = Path(file_path)
    content = (
        f"mobile={account['mobile']}\n"
        f"password_hash={account['password_hash']}\n"
    )
    path.write_text(content, encoding="utf-8")


def verify_mobile(entered_mobile, registered_mobile):
    """Return True only when the entered number matches the registered one."""
    return entered_mobile == registered_mobile


def generate_otp():
    """Generate a six-digit numeric OTP."""
    return str(random.randint(100000, 999999))


def verify_otp(entered_otp, generated_otp):
    """Verify the OTP once; the caller discards it after this check."""
    return entered_otp == generated_otp


def hash_password(password):
    """Create a SHA-256 hash so the plain password is not stored in the file."""
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


def validate_new_password(new_password, old_password_hash):
    """
    Require at least 8 characters, at least one digit,
    and a password different from the previous password.
    """
    if len(new_password) < 8:
        return False, "Password must contain at least 8 characters."

    if not any(character.isdigit() for character in new_password):
        return False, "Password must contain at least one digit."

    if hash_password(new_password) == old_password_hash:
        return False, "New password must be different from the old password."

    return True, "Password is valid."
