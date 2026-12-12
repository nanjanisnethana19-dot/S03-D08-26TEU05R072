
"""
Movie Theatre Password Reset with OTP
Project ID: S03-D08
Python for Scientific Computing Lab
"""

from pathlib import Path

from reset import (
    load_account,
    save_account,
    verify_mobile,
    generate_otp,
    verify_otp,
    validate_new_password,
    hash_password
)


DATA_FILE = Path(__file__).with_name("theatre.txt")


# LOGIN FUNCTION
def login():

    account = load_account(DATA_FILE)

    print("\n========== THEATRE LOGIN ==========")

    mobile = input("Enter registered mobile number: ").strip()
    password = input("Enter password: ")

    if mobile != account["mobile"]:
        print("Login failed: Mobile number not recognised.")
        return

    if hash_password(password) == account["password_hash"]:
        print("\nLogin successful!")
        print("Welcome to the Movie Theatre!")
    else:
        print("\nLogin failed: Incorrect password.")


# FORGOT PASSWORD FUNCTION
def forgot_password():

    account = load_account(DATA_FILE)

    print("\n========== FORGOT PASSWORD ==========")

    # Step 1: Mobile verification
    mobile = input("Enter registered mobile number: ").strip()

    if not verify_mobile(mobile, account["mobile"]):
        print("Mobile number verification failed!")
        return

    print("Mobile number verified successfully!")

    # Step 2: Generate OTP
    otp = generate_otp()

    print("\n================================")
    print("          OTP GENERATED")
    print("================================")
    print("Your OTP is:", otp)
    print("================================")

    # Step 3: Verify OTP
    entered_otp = input("Enter the 6-digit OTP: ").strip()

    if not verify_otp(entered_otp, otp):
        print("\nInvalid OTP!")
        print("Password reset failed.")
        return

    print("\nOTP verified successfully!")

    # Step 4: Enter new password
    new_password = input("Enter new password: ")

    is_valid, message = validate_new_password(
        new_password,
        account["password_hash"]
    )

    if not is_valid:
        print(message)
        return

    # Step 5: Confirm password
    confirm_password = input("Confirm new password: ")

    if new_password != confirm_password:
        print("Passwords do not match!")
        return

    # Step 6: Save new password
    account["password_hash"] = hash_password(new_password)

    save_account(DATA_FILE, account)

    print("\n================================")
    print("Password meets the rules.")
    print("Password reset successful!")
    print("================================")


# MAIN MENU
def main():

    # Create sample account if file does not exist
    if not DATA_FILE.exists():

        sample_account = {
            "mobile": "9876543221",
            "password_hash": hash_password("password")
        }

        save_account(DATA_FILE, sample_account)

    while True:

        print("\n====================================")
        print("       MOVIE THEATRE SYSTEM")
        print("====================================")

        print("1. Login")
        print("2. Forgot Password / Reset with OTP")
        print("3. Exit")

        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":

            login()

        elif choice == "2":

            forgot_password()

        elif choice == "3":

            print("\nThank you for using Movie Theatre System!")
            break

        else:

            print("\nInvalid choice! Please enter 1, 2, or 3.")


# PROGRAM STARTING POINT
if __name__ == "__main__":
    main()
