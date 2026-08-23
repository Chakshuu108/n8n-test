from auth.middleware import authenticate

def login(token):
    authenticate(token)
    return {"message": "Login successful"}
