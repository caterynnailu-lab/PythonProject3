import data
import sender_stand_request

def test_create_user_2_letter_in_first_name_get_success_response():
    user_body = data.get_user_body("Aa")

    user_response = sender_stand_request.post_new_user(user_body)

    assert user_response.status_code == 201
    assert user_response.json()["authToken"] != ""