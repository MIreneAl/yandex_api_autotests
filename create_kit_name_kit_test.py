import data
import sender_stand_request
import configuration


def get_kit_body(name):
    """
    Подготавливает тело запроса для создания набора.
    
    Args:
        name (str): Название набора
        
    Returns:
        dict: Тело запроса с указанным именем
    """
    current_body = data.kit_body.copy()
    current_body["name"] = name
    return current_body


def get_auth_token():
    """
    Создает нового пользователя и возвращает токен авторизации.
    
    Returns:
        str: Токен авторизации
    """
    user_response = sender_stand_request.post_new_user(data.user_body)
    return user_response.json()["authToken"]


def positive_assert(name):
    """
    Выполняет позитивную проверку создания набора.
    
    Args:
        name (str): Название набора для тестирования
    """
    kit_body = get_kit_body(name)
    auth_token = get_auth_token()
    
    kit_response = sender_stand_request.post_new_client_kit(
        kit_body, auth_token
    )

    assert kit_response.status_code == 201

    response_data = kit_response.json()
    assert response_data["name"] == name


def negative_assert_code_400(name):
    """
    Выполняет негативную проверку с ожиданием кода 400.
    
    Args:
        name: Название набора для тестирования (может быть любого типа)
    """
    auth_token = get_auth_token()
    kit_body = get_kit_body(name)
    
    kit_response = sender_stand_request.post_new_client_kit(
        kit_body, auth_token
    )

    assert kit_response.status_code == 400


def negative_assert_code_400_no_body(kit_body):
    """
    Выполняет негативную проверку для случая без параметра name.
    
    Args:
        kit_body (dict): Тело запроса без параметра name
    """
    auth_token = get_auth_token()

    kit_response = sender_stand_request.post_new_client_kit(
        kit_body, auth_token
    )

    assert kit_response.status_code == 400


def test_create_kit_1_letter_in_name_get_success_response():
    """Тест 1: Успешное создание набора с именем из 1 символа."""
    positive_assert("a")


def test_create_kit_511_letter_in_name_get_success_response():
    """Тест 2: Успешное создание набора с именем из 511 символов."""
    positive_assert(
        "Abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
        "abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
        "abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
        "abcdabcdabcdabcdabcdabcdabcdabcdAbcdabcdabcdabcdabcdabcdabcdabcd"
        "abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
        "abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
        "abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
        "abcdabcdabcdabcdabcdabcdabcdabC"
    )


def test_create_kit_empty_name_get_error_response():
    """Тест 3: Ошибка при создании набора с пустым именем."""
    negative_assert_code_400("")


def test_create_kit_512_letter_in_name_get_error_response():
    """Тест 4: Ошибка при создании набора с именем из 512 символов."""
    negative_assert_code_400(
        "Abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
        "abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
        "abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
        "abcdabcdabcdabcdabcdabcdabcdabcdAbcdabcdabcdabcdabcdabcdabcdabcd"
        "abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
        "abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
        "abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
        "abcdabcdabcdabcdabcdabcdabcdabcD"
    )


def test_create_kit_english_letter_in_name_get_success_response():
    """Тест 5: Успешное создание набора с английскими буквами."""
    positive_assert("QWErty")


def test_create_kit_russian_letter_in_name_get_success_response():
    """Тест 6: Успешное создание набора с русскими буквами."""
    positive_assert("Мария")


def test_create_kit_special_symbol_in_name_get_success_response():
    """Тест 7: Успешное создание набора со спецсимволами."""
    positive_assert("\"№%@\",")


def test_create_kit_has_space_in_name_get_success_response():
    """Тест 8: Успешное создание набора с пробелами в имени."""
    positive_assert(" Человек и КО ")


def test_create_kit_has_number_in_name_get_success_response():
    """Тест 9: Успешное создание набора с цифрами."""
    positive_assert("123")


def test_create_kit_no_name_get_error_response():
    """Тест 10: Ошибка при отсутствии параметра name в запросе."""
    kit_body = data.kit_body.copy()
    kit_body.pop("name")
    negative_assert_code_400_no_body(kit_body)


def test_create_kit_has_num_in_name_get_error_response():
    """Тест 11: Ошибка при передаче числа вместо строки в параметре name."""
    negative_assert_code_400(123)
