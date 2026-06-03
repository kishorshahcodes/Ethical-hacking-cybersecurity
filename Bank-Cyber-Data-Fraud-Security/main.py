
from core.login_system import authenticate
from core.otp_auth import generate_otp, verify_otp

print("CyberBank Security Suite Demo")

user = input("Username: ")
pwd = input("Password: ")

if authenticate(user, pwd):
    otp = generate_otp()
    print("OTP sent:", otp)

    user_otp = input("Enter OTP: ")
    if verify_otp(user_otp, otp):
        print("Login successful")
    else:
        print("Invalid OTP")
else:
    print("Login failed")
