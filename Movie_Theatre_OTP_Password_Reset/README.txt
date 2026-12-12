MOVIE THEATRE PASSWORD RESET WITH OTP
Project ID: S03-D08

FILES
-----
main.py      Main menu, login and password-reset workflow.
reset.py     Mobile verification, OTP, password validation and file functions.
theatre.txt  Sample account data.

HOW TO RUN
----------
1. Install Python 3.
2. Keep all three files in the same folder.
3. Open that folder in VS Code.
4. Open the terminal (Terminal > New Terminal).
5. Run: python main.py

SAMPLE ACCOUNT
--------------
Registered mobile: 9876543221
Initial password:  password
The initial password is "password" (8 characters, but no digit); reset it
to a password that has at least 8 characters and at least one digit.

DEMO FLOW
---------
1. Choose 2 (Forgot Password).
2. Enter mobile number: 9876543221
3. Copy the OTP shown in the terminal and enter it.
4. Enter a new password such as Movie1234.
5. Confirm the new password.
6. Choose 1 to test login with the new password.

IMPORTANT
---------
For this classroom project, the OTP is printed in the terminal. A real
application should send it through an SMS gateway and should add OTP expiry,
rate limiting, secure secret management, and a production-grade password
hashing algorithm such as Argon2 or bcrypt.

The account password is stored as a SHA-256 hash, not as plain text.
