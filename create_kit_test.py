import sender_stand_request
import data

# создаю нового пользователя и получаю authToken
def get_auth_token():
    user_response = sender_stand_request.post_new_user(data.user_body)
    assert user_response.status_code == 201
    return user_response.json()["authToken"]

# функция для позитивного теста (ответ 201)
def positive_assert_kit(kit_body):
    auth_token = get_auth_token()
    
    response = sender_stand_request.post_new_kit(kit_body, auth_token)
    
    assert response.status_code == 201
    assert response.json()["name"] == kit_body["name"]

# функция для негативного теста (ответ 400)
def negative_assert_kit(kit_body):
    auth_token = get_auth_token()
    
    response = sender_stand_request.post_new_kit(kit_body, auth_token)
    assert response.status_code == 400

# ==================== ТЕСТЫ ПО ЧЕК-ЛИСТУ ====================

# 1. Допустимое количество символов (1)
def test_create_kit_1_letter_get_success_response():
    kit_body = {"name": "a"}
    positive_assert_kit(kit_body)

# 2. Допустимое количество символов (511)
def test_create_kit_511_letter_get_success_response():
    kit_body = data.kit_body_511
    positive_assert_kit(kit_body)

# 3. Количество символов меньше допустимого (0)
def test_create_kit_0_letter_get_error_response():
    kit_body = {"name": ""}
    negative_assert_kit(kit_body)

# 4. Количество символов больше допустимого (512)
def test_create_kit_512_letter_get_error_response():
    kit_body = data.kit_body_512
    negative_assert_kit(kit_body)

# 5. Разрешены английские буквы
def test_create_kit_english_letter_get_success_response():
    kit_body = {"name": "QWErty"}
    positive_assert_kit(kit_body)

# 6. Разрешены русские буквы
def test_create_kit_russian_letter_get_success_response():
    kit_body = {"name": "Мария"}
    positive_assert_kit(kit_body)

# 7. Разрешены спецсимволы
def test_create_kit_special_symbol_get_success_response():
    kit_body = {"name": "\"№%@\","}
    positive_assert_kit(kit_body)

# 8. Разрешены пробелы
def test_create_kit_space_get_success_response():
    kit_body = {"name": " Человек и КО "}
    positive_assert_kit(kit_body)

# 9. Разрешены цифры
def test_create_kit_number_get_success_response():
    kit_body = {"name": "123"}
    positive_assert_kit(kit_body)

# 10. Параметр не передан в запросе
def test_create_kit_no_name_get_error_response():
    kit_body = {}
    auth_token = get_auth_token()
    response = sender_stand_request.post_new_kit(kit_body, auth_token)
    assert response.status_code == 400

# 11. Передан другой тип параметра (число)
def test_create_kit_number_type_get_error_response():
    kit_body = {"name": 123}
    auth_token = get_auth_token()
    response = sender_stand_request.post_new_kit(kit_body, auth_token)
    assert response.status_code == 400