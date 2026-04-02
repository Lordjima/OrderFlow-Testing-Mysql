def create_user_payload(email: str, first_name: str, last_name: str) -> dict:
    if not email:
        raise ValueError("email obligatoire")
    return {
        "email": email,
        "first_name": first_name,
        "last_name": last_name,
    }


def create_user(user: dict, email_service) -> dict:
    email_service(user["email"], "Bienvenue")
    return user


def notify(email: str, email_service) -> bool:
    email_service(email, "OK")
    return True
