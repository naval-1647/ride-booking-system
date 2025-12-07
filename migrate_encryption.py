from cryptography.fernet import Fernet
from riding.core.database import db  # adjust to your DB import

# Use your permanent key here
fernet = Fernet(b"Cw7AZI-St3amarl9QgstZKJjaW5afZh6dRb7eUU52Rg=")

users = list(db["users"].find({}))

for u in users:
    try:
        phone = u.get("phone", "")

        # If the phone looks like it's already encrypted, just skip
        if phone.startswith("gAAAAA"):
            try:
                _ = fernet.decrypt(phone.encode())  # test decryption
                continue  # already fine
            except:
                pass  # broken encrypted value → reset

        # Otherwise, reset phone (dummy number or empty string)
        new_phone = "0000000000"  # or leave "" and let users re-enter later
        encrypted = fernet.encrypt(new_phone.encode()).decode()

        db["users"].update_one(
            {"_id": u["_id"]},
            {"$set": {"phone": encrypted}}
        )
        print(f"✅ Reset phone for user {u['_id']}")
    except Exception as e:
        print(f"⚠️ Skipping user {u['_id']}, error: {e}")
