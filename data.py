headers = {
    "Content-Type": "application/json"
}

user_body = {
    "firstName": "Anatoli",
    "phone": "+11234567890",
    "address": "123 Main St"
}

def get_user_body(first_name):
    current_body = user_body.copy()
    current_body["firstName"] = first_name
    return current_body