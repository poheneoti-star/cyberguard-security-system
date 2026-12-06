print("========================================")
print("           CYBERGUARD v1.0")
print("     PERSONAL SECURITY MONITORING SYSTEM")
print("========================================")
print()
print("Welcome, Security Analyst!")
print()
print("Your mission is to monitor account")
print("information and identify potential threats.")
print()
print("Starting security assessment...")
print()

username = str(input("Username: "))
email_address = str(input("Email address: "))
password_length = len(str(input("Password: ")))
age = int(input("Age: "))
ip_address = str(input("IP address: "))
failed_login_attempts = int(input("Failed login attempts: "))
account_status_input = str(input("Account status (Active or Inactive): "))

if account_status_input.strip().lower() == "active":
    account_active = True
else:
    account_active = False

login_risk_ratio = float(failed_login_attempts) / 5.0

if type(username) == str and type(age) == int and type(login_risk_ratio) == float and type(account_active) == bool:
    print("\nAccount data types verified.")

if password_length < 8:
    strength_assessment = "WEAK"
elif password_length <= 11:
    strength_assessment = "MODERATE"
else:
    strength_assessment = "STRONG"

if failed_login_attempts == 0:
    login_threat_message = "[INFO] No failed login attempts detected."
elif failed_login_attempts < 5:
    login_threat_message = "[LOW] Low security alert."
else:
    login_threat_message = "[CRITICAL] Multiple failed login attempts!"

if not account_active:
    account_status_message = "[WARNING] Account access is currently disabled."
elif failed_login_attempts < 5:
    account_status_message = "[INFO] No critical login threat detected."
else:
    account_status_message = "[WARNING] Possible brute-force attack detected."

if failed_login_attempts >= 5:
    threat_level = "HIGH"
    recommendation = "Investigate the login activity and secure the account immediately."
elif not account_active:
    threat_level = "MEDIUM"
    recommendation = "Confirm the account should remain inactive and review recent activity."
elif failed_login_attempts > 0:
    threat_level = "LOW"
    recommendation = "Review the failed login attempts and continue monitoring the account."
else:
    threat_level = "LOW"
    recommendation = "Continue monitoring the account for suspicious activity."

print()
print("========================================")
print("          CYBERGUARD SECURITY REPORT")
print("========================================")
print()
print("USER INFORMATION")
print("----------------------------------------")
print("Username:", username)
print("Email:", email_address)
print("Age:", age)
print("IP Address:", ip_address)
if account_active:
    print("Account Status: ACTIVE")
else:
    print("Account Status: INACTIVE")
print()
print("SECURITY ANALYSIS")
print("----------------------------------------")
print("Password Assessment:", strength_assessment)
print("Failed Login Attempts:", failed_login_attempts)
print("Login Risk Ratio:", login_risk_ratio)
print()
print("THREAT DETECTION")
print("----------------------------------------")
print(login_threat_message)
print(account_status_message)
print()
print("FINAL SECURITY STATUS")
print("----------------------------------------")
print("THREAT LEVEL:", threat_level)
print()
print("RECOMMENDATION:")
print(recommendation)
print()
print("========================================")
print("          END OF SECURITY REPORT")
print("========================================")
