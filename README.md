# CyberGuard Personal Account Security Monitoring System

A beginner-friendly Python security monitoring simulation. It collects basic
account information, checks password length and failed login activity, and
prints a report. The password is used only for the length assessment and is
never included in the report.

## Run

```bash
python3 cyberguard.py
```

Enter an account status of `Active` or `Inactive`. The program reports no
failed attempts for zero, a low alert for one to four attempts, and a critical
brute-force warning for five or more attempts. Inactive accounts receive a
separate access-disabled warning.