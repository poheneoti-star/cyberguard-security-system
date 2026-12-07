# cyberguard-security-system
# CyberGuard v1.0
### Personal Account Security Monitoring System

CyberGuard is a beginner Python project that simulates a security monitoring tool.
It collects account information, analyses login activity, checks password strength,
identifies potential threats and generates a security report for an analyst.

## Features

- **Welcome screen** – a professional banner when the program starts
- **User information collection** – username, email, password, age, IP address,
  failed login attempts and account status
- **Password strength checker** – rates passwords as Weak (under 8 characters),
  Moderate (8–11) or Strong (12+)
- **Security threat detection**
  - 0 failed attempts → no failed login attempts detected
  - 1–4 failed attempts → low security alert
  - 5 or more → critical warning: possible brute-force attack
  - Inactive account → account access is currently disabled
- **Security analyst report** – a report that changes based on the information
  entered. The password is never displayed.

## Python concepts used

- Variables and variable naming
- Strings, integers and Booleans
- `input()` and `print()`
- `type()` and type conversion with `int()` and `str()`
- Assignment and comparison operators
- `if`, `elif` and `else` statements

## How to run

1. Install [Python 3](https://www.python.org/downloads/).
2. Download or clone this repository.
3. Open a terminal in the project folder and run:

   python cyberguard.py

4. Answer the questions on screen to generate a security report.

## Test scenarios

| Test | Failed attempts | Status | Password | Expected result |
|---|---|---|---|---|
| Normal account | 0 | Active | SecurePass123 | Low threat |
| Suspicious account | 7 | Active | mypassword123 | Critical brute-force warning |
| Disabled account | 2 | Inactive | hello123 | Account inactive warning |

## ⚠️ Disclaimer

This is an educational project. The password check is based on length only and
is not a complete password security assessment. Only use sample data, never
real passwords or credentials.

## Author

Phyllis Ohene Oti – built as part of the Educ8Africa Python programme.
