import data
import sender_stand_request

def get_kit_body(kit_name):
    current_kid_body = data.kit_body.copy()
    current_kid_body["name"] = kit_name
    return current_kid_body

def get_new_user_token():
    response = sender_stand_request.post_new_user(data.user_body)
    token = response.json()["authToken"]
    return token

def possitive_assert(kit_body):
    response = sender_stand_request.post_new_client_kit(kit_body, get_new_user_token())

    assert response.status_code == 201
    assert kit_body["name"] == response.json()["name"]

def negative_assert(kit_body):
    response = sender_stand_request.post_new_client_kit(kit_body, get_new_user_token())

    assert response.status_code == 400

def test_1_nombre_1_caracter():
    current_kit_body = get_kit_body(data.test_1)
    possitive_assert(current_kit_body)

def test_2_nombre_511_caracteres():
    current_kit_body = get_kit_body(data.test_2)
    possitive_assert(current_kit_body)

def test_3_nombre_vacio():
    current_kit_body = get_kit_body(data.test_3)
    negative_assert(current_kit_body)

def test_4_nombre_con_512_letras():
    current_kit_body = get_kit_body(data.test_4)
    negative_assert(current_kit_body)

def test_5_nombre_con_caracteres_especiales():
    current_kit_body = get_kit_body(data.test_5)
    possitive_assert(current_kit_body)

def test_6_nombre_con_espacios():
    current_kit_body = get_kit_body(data.test_6)
    possitive_assert(current_kit_body)

def test_7_nombre_con_numeros():
    current_kit_body = get_kit_body(data.test_7)
    possitive_assert(current_kit_body)

def test_8_sin_parametros():
    current_kit_body = get_kit_body(data.test_8)
    negative_assert(current_kit_body)

def test_9_diferente_parametro():
    current_kit_body = get_kit_body(data.test_9)
    negative_assert(current_kit_body)
