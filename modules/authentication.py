import hashlib
import hmac
import os

from database import get_connection


def hash_password(password):
    salt = os.urandom(16)

    hashed = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        salt,
        260000
    )

    return salt.hex() + "$" + hashed.hex()


def verify_password(password, stored_password):
    try:
        salt, stored_hash = stored_password.split("$", 1)

        hashed = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode(),
            bytes.fromhex(salt),
            260000
        )

        return hmac.compare_digest(hashed.hex(), stored_hash)

    except Exception:
        return False


def register_user(full_name, email, password):
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(
            "SELECT user_id FROM users WHERE email = %s",
            (email.lower().strip(),)
        )

        if cursor.fetchone():
            return False, "Email already registered."

        cursor.execute(
            """
            INSERT INTO users (full_name, email, password)
            VALUES (%s, %s, %s)
            """,
            (
                full_name.strip(),
                email.lower().strip(),
                hash_password(password)
            )
        )

        connection.commit()

        return True, "Registration successful."

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()


def login_user(email, password):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute(
            """
            SELECT user_id, full_name, email, password
            FROM users
            WHERE email = %s
            """,
            (email.lower().strip(),)
        )

        user = cursor.fetchone()

        if user and verify_password(password, user["password"]):
            return {
                "user_id": user["user_id"],
                "full_name": user["full_name"],
                "email": user["email"]
            }

        return None

    finally:
        cursor.close()
        connection.close()