from email_validator import validate_email, EmailNotValidError


def validate_user(email, password):

    try:
        validate_email(email)
    except EmailNotValidError:
        return False, "Invalid Email"

    if len(password) < 6:
        return False, "Password must be at least 6 characters"

    return True, ""