from auth.token import validate_token

def authenticate(token):
    if not validate_token(token):
        raise Exception("Invalid token")
    return True
