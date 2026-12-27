# Account Security Audit

## Description

Account Security Audit is a Python-based security automation tool
that analyzes simulated user accounts.

The project was developed for the Programming and Automation
for Security course.

## Security Checks

The program performs two security checks.

1. **Admin without MFA**
   Identifies enabled administrator accounts without
   multi-factor authentication (MFA).

2. **Inactive accounts**
   Identifies enabled accounts that have not logged in
   for more than 90 days.

## Project Structure

- `main.py` – Contains the main program and security checks.
- `accounts.json` – Contains simulated user account data.
- `test_main.py` – Contains automated tests.
- `README.md` – Explains the project and how to run it.
- `report.docx` – Contains the individual project report.

## Requirements

- Python 3
- Visual Studio Code (optional)

No external Python packages are required.

## How to Run the Program

Open the terminal in the project folder and run:

```powershell
python main.py
```

## How to Run the Tests

Run the following command:

```powershell
python test_main.py
```

The project contains eight automated test cases.

If all tests pass, the terminal will display:

```text
All 8 tests passed!
```

## Error Handling

The program handles the following errors:

- Missing JSON file
- Invalid JSON format
- Invalid account data

The security analysis stops if the input data is invalid.

## Example Results

The program generates a security report showing:

- Number of accounts checked
- Number of security findings
- Username of the affected account
- Description of each finding

## Limitations

- This project uses simulated data and does not connect to a real account system.
- It supports only two roles, `admin` and `user`.
- It reports security findings without modifying accounts.
- The report covers only the two defined security rules.
  An account with no findings may still have other security issues.
- Duplicate usernames are not checked.

## AI Usage

AI was used to help explain Python concepts and suggest code and tests. I ran the tests and compared the results with the defined rules.


