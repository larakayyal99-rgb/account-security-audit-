from main import (
    validate_account,
    check_admin_mfa,
    check_inactive_account,
    analyze_accounts,
    load_accounts
)

from pathlib import Path
from tempfile import TemporaryDirectory


# Create a test account
def create_user():
    return {
        "username": "test_user",
        "role": "user",
        "enabled": True,
        "mfa_enabled": True,
        "days_since_login": 10
    }


# Test 1 - Normal account
user = create_user()

assert validate_account(user) is True
assert analyze_accounts([user]) == []

print("Test 1 passed")


# Test 2 - Admin without MFA
user = create_user()
user["role"] = "admin"
user["mfa_enabled"] = False

assert check_admin_mfa(user) is True

print("Test 2 passed")


# Test 3 - Admin with MFA
user = create_user()
user["role"] = "admin"

assert check_admin_mfa(user) is False

print("Test 3 passed")


# Test 4 - 90 days
user = create_user()
user["days_since_login"] = 90

assert check_inactive_account(user) is False

print("Test 4 passed")


# Test 5 - 91 days
user = create_user()
user["days_since_login"] = 91

assert check_inactive_account(user) is True

print("Test 5 passed")


# Test 6 - Invalid data
user = create_user()
user["days_since_login"] = "hello"

assert validate_account(user) is False

print("Test 6 passed")


# Test 7 - Missing file
with TemporaryDirectory() as folder:
    missing_file = Path(folder) / "missing.json"

    try:
        load_accounts(missing_file)

    except FileNotFoundError:
        print("Test 7 passed")

    else:
        raise AssertionError("Expected FileNotFoundError")


# Test 8 - Both security rules
user = create_user()
user["role"] = "admin"
user["mfa_enabled"] = False
user["days_since_login"] = 120

findings = analyze_accounts([user])

assert len(findings) == 2

assert findings[0]["issue"] == "Admin without MFA"
assert findings[1]["issue"] == "Inactive account"

print("Test 8 passed")


# Test 9 - Invalid JSON
import json

with TemporaryDirectory() as folder:
    invalid_file = Path(folder) / "invalid.json"
    invalid_file.write_text("{invalid", encoding="utf-8")

    try:
        load_accounts(invalid_file)
    except json.JSONDecodeError:
        print("Test 9 passed")
    else:
        raise AssertionError("Expected JSONDecodeError")

print("\nAll 9 tests passed!")
  
