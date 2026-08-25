from database.mongodb import user_collection
from auth.password_utils import hash_password, verify_password
from auth.jwt_handler import create_access_token


# ---------------- Signup ---------------- #

def signup_user(user):

    existing_user = user_collection.find_one(
        {"email": user.email}
    )

    if existing_user:
        return {
            "success": False,
            "message": "User already exists."
        }

    document = {
        "name": user.name,
        "email": user.email,
        "password": hash_password(user.password)
    }

    user_collection.insert_one(document)

    return {
        "success": True,
        "message": "User created successfully."
    }


# ---------------- Login ---------------- #

def login_user(user):

    existing_user = user_collection.find_one(
        {"email": user.email}
    )

    if not existing_user:
        return {
            "success": False,
            "message": "User not found."
        }

    valid = verify_password(
        user.password,
        existing_user["password"]
    )

    if not valid:
        return {
            "success": False,
            "message": "Incorrect password."
        }

    token = create_access_token(
        {
            "email": existing_user["email"],
            "name": existing_user["name"]
        }
    )

    return {
        "success": True,
        "access_token": token,
        "name": existing_user["name"],
        "email": existing_user["email"]
    }