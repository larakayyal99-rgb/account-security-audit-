import json


# Validate account data
def validate_account(user):
    if not isinstance(user, dict):
        return False

    if not isinstance(user.get("username"), str):
        return False

    if not user["username"].strip():
        return False

    if user.get("role") not in ("admin", "user"):
        return False

    if not isinstance(user.get("enabled"), bool):
        return False

    if not isinstance(user.get("mfa_enabled"), bool):
        return False

    days = user.get("days_since_login")

    if type(days) is not int or days < 0:
        return False

    return True


# Kontroll 1 - Admin utan MFA
def check_admin_mfa(user):
    if user["enabled"] and user["role"] == "admin" and not user["mfa_enabled"]:
        return True
    return False


# Kontroll 2 - Inaktivt konto
def check_inactive_account(user):
    if user["enabled"] and user["days_since_login"] > 90:
        return True
    return False


# Read and validate JSON
def load_accounts(path):
    with open(path, encoding="utf-8") as file:
        users = json.load(file)

    if not isinstance(users, list) or not users:
        raise ValueError("Expected a non-empty list of accounts.")

    for user in users:
        if not validate_account(user):
            raise ValueError("Invalid account data.")

    return users


# Analyze accounts
def analyze_accounts(users):
    findings = []

    for user in users:

        if check_admin_mfa(user):
            findings.append({
                "username": user["username"],
                "issue": "Admin without MFA"
            })

        if check_inactive_account(user):
            findings.append({
                "username": user["username"],
                "issue": "Inactive account"
            })

    return findings


# Main program
def main():
    try:
        users = load_accounts("accounts.json")

    except FileNotFoundError:
        print("Error: accounts.json was not found.")
        return 1

    except json.JSONDecodeError:
        print("Error: Invalid JSON format.")
        return 1

    except (OSError, UnicodeError) as error:
        print(f"Error reading file: {error}")
        return 1

    except ValueError as error:
        print(f"Error: {error}")
        return 1

    findings = analyze_accounts(users)

    print("\n===== SECURITY AUDIT REPORT =====")
    print("Checks performed:")
    print("- Admin without MFA")
    print("- Inactive accounts over 90 days")
    print(f"Accounts checked: {len(users)}")
    print(f"Security findings: {len(findings)}")

    if len(findings) == 0:
        print("No security findings.")

    else:
        for finding in findings:
            print(f"Username: {finding['username']}")
            print(f"Issue: {finding['issue']}")
            print("--------------------")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
