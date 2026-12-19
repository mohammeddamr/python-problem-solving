"""Password Retry Gatekeeper | Day 04 | Videos 41–50.
Independent solution: see README.md. No finished solution included.
"""


# ## Requirements

# 1. Normalize the username with `strip().lower()`.
# 2. If the username is unknown, print `UNKNOWN ACCOUNT` and finish without asking for a password.
# 3. If the account is locked, print `ACCOUNT LOCKED` and finish without asking for a password.
# 4. Otherwise prompt `Password: ` and `OTP: ` for each attempt, with a maximum of `max_attempts`.
# 5. Authentication succeeds only when **both** entered values match the account's stored values exactly (case-sensitive).
# 6. After each failed attempt print `FAILED ATTEMPT N`, where N is the 1-based attempt count.
# 7. End the loop immediately **by making the loop condition false** on success; do not require `break` (taught after video 50).
# 8. On successful login print `ACCESS GRANTED`. If all attempts fail, print `ACCESS DENIED`.
# 9. Always print `Attempts Used: N` and `Attempts Remaining: N` for known, unlocked accounts.
# 10. The code must work for all successful-attempt positions and the all-failed case without changing the logic.

# ## Expected Output

# Example 1 — Input sequence:

# ```text
# mona
# wrong
# 8142
# Key#2026
# 0000
# Key#2026
# 8142
# ```

# Expected response lines (prompts omitted):

# ```text
# FAILED ATTEMPT 1
# FAILED ATTEMPT 2
# ACCESS GRANTED
# Attempts Used: 3
# Attempts Remaining: 0
# ```

# Example 2 — With username `omar`, expected output is just:

# ```text
# ACCOUNT LOCKED
# ```

accounts = {
    "mona": {"password": "Key#2026", "otp": "8142", "locked": False},
    "omar": {"password": "Node!123", "otp": "9900", "locked": True}
}
max_attempts = 3

username_raw = input("Username: ")
# Ask for a password and one-time code inside your loop only when allowed.
# TODO: Validate the account before prompting for credentials.
# TODO: Use a while loop controlled by attempts and authentication status.
# TODO: Print success/failure and attempts used/remaining.

username=username_raw.strip().lower()
if username in accounts:
    user=accounts[username]
    if not user["locked"]:
        trial=0
        while trial<max_attempts:
            password=input("password:")
            otp=input("otp:")
            if password==user["password"] and otp==user["otp"]:
                print(f"""
ACCESS GRANTED
Attempts Used: {trial+1}
Attempts Remaining: {max_attempts-trial}""")
                break
            else:
                print(f"FAILED ATTEMPT {trial+1}")
                trial+=1
        else:
            print("ACCESS DENIED")
    else:
        print("ACCOUNT LOCKED")
else:
    print("UNKNOWN ACCOUNT")



# ## Requirements

# 1. Normalize the username with `strip().lower()`.
# 2. If the username is unknown, print `UNKNOWN ACCOUNT` and finish without asking for a password.
# 3. If the account is locked, print `ACCOUNT LOCKED` and finish without asking for a password.
# 4. Otherwise prompt `Password: ` and `OTP: ` for each attempt, with a maximum of `max_attempts`.
# 5. Authentication succeeds only when **both** entered values match the account's stored values exactly (case-sensitive).
# 6. After each failed attempt print `FAILED ATTEMPT N`, where N is the 1-based attempt count.
# 7. End the loop immediately **by making the loop condition false** on success; do not require `break` (taught after video 50).
# 8. On successful login print `c`. If all attempts fail, print `ACCESS DENIED`.
# 9. Always print `Attempts Used: N` and `Attempts Remaining: N` for known, unlocked accounts.
# 10. The code must work for all successful-attempt positions and the all-failed case without changing the logic.
