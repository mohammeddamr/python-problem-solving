"""Account Migration Auditor | Day 04 | Videos 41–50.
Independent solution: see README.md. No finished solution included.
"""

# TODO: Normalize and validate records with while + if / elif / else.
# TODO: Use set membership to detect already-migrated emails.
# TODO: Print decisions, counters, and the ordered migrated list.


# ## Requirements

# 1. Process every account using `while`, preserving the input order.
# 2. Normalize an email by removing surrounding whitespace and lowercasing it; normalize the role similarly.
# 3. Apply these checks **in order**, stopping at the first failing rule for each record:
#    - Email must contain exactly one `@` and have a nonempty part before and after it (`BAD_EMAIL`).
#    - Domain after `@` must be in `allowed_domains` (`UNSUPPORTED_DOMAIN`).
#    - Role must be in `allowed_roles` (`INVALID_ROLE`).
#    - `active` must be `True` (`INACTIVE`).
#    - Email must not already be in the set of **successfully migrated** accounts (`DUPLICATE`).
#    - Otherwise: `MIGRATED`.
# 4. Print one line per input record in the form `01 | mona.ali@example.com | MIGRATED` or `03 | mona.ali@example.com | DUPLICATE`.
# 5. Maintain a set of migrated emails and a list preserving their migration order.
# 6. Print migrated/rejected counts, the ordered list, and the number of distinct migrated users.
# 7. Do not change the original `raw_accounts` records.

# ## Expected Output

# ```text
# 01 | mona.ali@example.com | MIGRATED
# 02 | omar@example.com | MIGRATED
# 03 | mona.ali@example.com | DUPLICATE
# 04 | guest@unsafe.net | UNSUPPORTED_DOMAIN
# 05 | noura@example.com | INACTIVE
# 06 | yusuf@example.com | MIGRATED
# 07 | bad-email | BAD_EMAIL

# Migrated: 3
# Rejected: 4
# Migrated Emails: ['mona.ali@example.com', 'omar@example.com', 'yusuf@example.com']
# Distinct Migrated: 3
# ```

raw_accounts = [
    {"email": "  Mona.ALI@Example.COM ", "role": "Admin", "active": True},
    {"email": "omar@example.com", "role": "member", "active": True},
    {"email": "mona.ali@example.com", "role": "admin", "active": True},
    {"email": "guest@unsafe.net", "role": "member", "active": True},
    {"email": "noura@example.com", "role": "EDITOR", "active": False},
    {"email": " yusuf@example.com ", "role": "Editor", "active": True},
    {"email": "bad-email", "role": "admin", "active": True}
]
allowed_domains = {"example.com", "company.org"}
allowed_roles = {"admin", "editor", "member"}
#sol
i,rej_count,acc_count=0,0,0
migrated_email=[]
while i<len(raw_accounts):
    current_acc=raw_accounts[i]
    current_email=raw_accounts[i]["email"].lower().strip()
    if len(current_email.split("@"))==2:
        if current_email.split("@")[1] in allowed_domains:
            if current_acc["role"].lower() in allowed_roles :
                if current_acc["active"]:
                    if not (current_email in migrated_email):
                        migrated_email.append(current_email)
                        result="MIGRATED"
                    else:
                        result="DUPLICATE"
                else:
                    result="INACTIVE"
            else:
                result="INVALID_ROLE"
        else:
            result="UNSUPPORTED_DOMAIN"
    else:
       result= "BAD_EMAIL"

    if result=="MIGRATED":
        acc_count+=1
    else:
        rej_count+=1

    print(f""" # {(i+1):02} | {current_email} | {result}""")
    i+=1

print(f"""
# Migrated: {acc_count}
# Rejected: {rej_count}
# Migrated Emails: {migrated_email}
# Distinct Migrated: {len(set(migrated_email))}
""")

# ## Requirements

# 4. Print one line per input record in the form `01 | mona.ali@example.com | MIGRATED` or `03 | mona.ali@example.com | DUPLICATE`.
# 5. Maintain a set of migrated emails and a list preserving their migration order.
# 6. Print migrated/rejected counts, the ordered list, and the number of distinct migrated users.
# 7. Do not change the original `raw_accounts` records.