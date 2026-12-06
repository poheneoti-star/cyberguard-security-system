print("||---------------------------------------||")
print("||                                       ||")
print("||            CYBERGUARD v1.0            ||")
print("|| PERSONAL SECURITY MONITORING SYSTEM   ||")
print("||                                       ||")
print("||_______________________________________||")
print("|| Analyst   : Phyllis Ohene Oti         ||")
print("|| Module    : Account Threat Assessment ||")
print("|| Status    : ONLINE                    ||")
print("||_______________________________________||")
print()
print("Welcome, Security Analyst!")
print(" mission: monitor account information \nand identify potential threats.")
print()
print()
userName = input(str("Username: "))
email = input(str("Email: "))
password = input(str("Password: "))
age = int(input("Age: "))
IP_address = input("IP: ")
failed_login_attempts = int(input("Failed Login Attempts: "))
account_status_answer = input("Account Status (Active/Inactive): ")

if account_status_answer == "active":
    account_status = True
    print("Account is active. Monitoring for threats...")
else:
    account_status = False
    print("Account is inactive.")


if failed_login_attempts == 0:
    print("No failed login attempts detected")
elif 1 <= failed_login_attempts <= 4:
    print("Low security alert")
elif failed_login_attempts >= 5:
    print("Critical warning: Possible brute-force attack")

if account_status and failed_login_attempts < 5:
    print("No critical login threat detected")

password_length = len(password)
if password_length < 8:
    password_assessment = "WEAK"
elif password_length <= 11:
    password_assessment = "MODERATE"
else:
    password_assessment = "STRONG"

threats = []
if failed_login_attempts >= 5:
    threats.append("[CRITICAL] Multiple failed login attempts!")
    threats.append("[WARNING] Possible brute-force attack detected.")
elif failed_login_attempts > 0:
    threats.append("[WARNING] Failed login attempts detected.")

if password_assessment == "WEAK":
    threats.append("[WARNING] Weak password detected.")
elif password_assessment == "MODERATE":
    threats.append("[WARNING] Password could be stronger.")

if failed_login_attempts >= 5:
    threat_level = "HIGH"
    recommendation = (
        "Investigate the login activity and secure\n"
        "the account immediately."
    )
elif failed_login_attempts > 0 or password_assessment != "STRONG":
    threat_level = "MEDIUM"
    recommendation = (
        "Review the account security and address\n"
        "the warnings listed above."
    )
else:
    threat_level = "LOW"
    recommendation = "Continue monitoring the account."

print()
print("-----------------------------------------")
print("          CYBERGUARD SECURITY REPORT")
print("-----------------------------------------")
print()
print("USER INFORMATION")
print("----------------------------------------")
print(f"Username: {userName}")
print(f"Email: {email}")
print(f"Age: {age}")
print(f"IP Address: {IP_address}")
account_status_label = "ACTIVE" if account_status else "INACTIVE"
print(f"Account Status: {account_status_label}")
print()
print("SECURITY ANALYSIS")
print("----------------------------------------")
print(f"Password Assessment: {password_assessment}")
print(f"Failed Login Attempts: {failed_login_attempts}")
print()
print("THREAT DETECTION")
print("----------------------------------------")
if threats:
    for threat in threats:
        print(threat)
else:
    print("[INFO] No immediate threats detected.")
print()
print("FINAL SECURITY STATUS")
print("----------------------------------------")
print(f"THREAT LEVEL: {threat_level}")
print()
print("RECOMMENDATION:")
print(recommendation)
print()
print("-----------------------------------------")
print("          END OF SECURITY REPORT")
    