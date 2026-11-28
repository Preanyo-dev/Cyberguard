# CYBERGUARD v1.0 - Personal Account Security Monitoring System

# ---------- Feature 1: Welcome screen ----------
print("========================================")
print("           CYBERGUARD v1.0")
print("  PERSONAL SECURITY MONITORING SYSTEM")
print("========================================")
print()
print("Welcome, Security Analyst!")
print()
print("Your mission is to monitor account")
print("information and identify potential threats.")
print()
print("Starting security assessment...")
print()

# ---------- Feature 2: User information collection ----------
username = input("Enter username: ")
email = input("Enter email address: ")
password = input("Enter password (use a sample one): ")
age = int(input("Enter age: "))
ip_address = input("Enter IP address: ")
failed_attempts = int(input("Enter number of failed login attempts: "))
status_input = input("Account status (Active/Inactive): ")

# Turn the typed answer into a Boolean.
# .lower() lets "Active", "ACTIVE" and "active" all work.
if status_input.lower() == "active":
    is_active = True
    status_text = "ACTIVE"
else:
    is_active = False
    status_text = "INACTIVE"

# ---------- Feature 4: Password strength checker ----------
password_length = len(password)

if password_length < 8:
    password_strength = "WEAK"
else:
    if password_length < 12:
        password_strength = "MODERATE"
    else:
        password_strength = "STRONG"

# How close the account is to the critical limit of 5 attempts
critical_limit = 5
limit_used = float(failed_attempts) / critical_limit * 100

# ---------- Feature 5: Security analyst report ----------
print()
print("========================================")
print("      CYBERGUARD SECURITY REPORT")
print("========================================")
print()
print("USER INFORMATION")
print("----------------------------------------")
print("Username: " + username)
print("Email: " + email)
print("Age: " + str(age))
print("IP Address: " + ip_address)
print("Account Status: " + status_text)
print()
print("SECURITY ANALYSIS")
print("----------------------------------------")
print("Password Assessment: " + password_strength)
print("Failed Login Attempts: " + str(failed_attempts))
print("Critical Limit Used: " + str(limit_used) + "%")
print()

# ---------- Feature 3: Security threat detection ----------
print("THREAT DETECTION")
print("----------------------------------------")

if failed_attempts == 0:
    print("[OK] No failed login attempts detected.")
else:
    if failed_attempts < critical_limit:
        print("[LOW] Low security alert.")
    else:
        print("[CRITICAL] Multiple failed login attempts!")
        print("[WARNING] Possible brute-force attack detected.")

if is_active == False:
    print("[WARNING] Account access is currently disabled.")
else:
    if failed_attempts < critical_limit:
        print("[OK] No critical login threat detected.")

print()
print("FINAL SECURITY STATUS")
print("----------------------------------------")

if failed_attempts >= critical_limit:
    print("THREAT LEVEL: HIGH")
    print()
    print("RECOMMENDATION:")
    print("Investigate the login activity and secure")
    print("the account immediately.")
else:
    print("THREAT LEVEL: LOW")
    print()
    print("RECOMMENDATION:")
    if is_active == False:
        print("Account is inactive. Confirm why it was")
        print("disabled before restoring access.")
    else:
        print("Continue routine monitoring.")

if password_strength != "STRONG":
    print("Use a password of 12 or more characters.")

# ---------- Data types used (technical requirement) ----------
print()
print("DATA TYPES")
print("----------------------------------------")
print("Username:", type(username))
print("Email:", type(email))
print("Password:", type(password))
print("Age:", type(age))
print("IP Address:", type(ip_address))
print("Failed Attempts:", type(failed_attempts))
print("Account Active:", type(is_active))
print("Limit Used:", type(limit_used))

print()
print("========================================")
print("         END OF SECURITY REPORT")
print("========================================")