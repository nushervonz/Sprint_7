import pytest
import allure
from ..methods import Methods
from ..data import CourierData
from ..data import DataForOrderCreate
from ..urls import Url
 

class TestCreateCourier:
    @allure.title("Тест создания курьера. Проверка: -курьера можно создать; "
    "-чтобы создать курьера, нужно передать в ручку все обязательные поля"
    "-запрос возвращает правильный код ответа; "
    "-успешный запрос возвращает ok: true ")
    def test_create_courier_successful(self,courier_creation_and_clean_up):
        response = courier_creation_and_clean_up
        assert response.status_code == 201
        assert response.json() == {"ok": True}
        

    @allure.title("Тест создания курьера. Проверка: -нельзя создать двух одинаковых курьеров; "
    "-если создать пользователя с логином, который уже есть, возвращается ошибка.")
    def test_create_the_same_courier_twice_not_allowed(self,courier_creation_and_clean_up):
        courier_creation_and_clean_up
        response= Methods.create_courier(body=CourierData.CURRIER_BODY)
        assert response.status_code == 409
        assert response.json()["message"] == "Этот логин уже используется. Попробуйте другой."
        

    @allure.title("Тест создания курьера. -если одного из полей нет, запрос возвращает ошибку.")
    def test_create_courier_missing_field_error(self):
        response = Methods.create_courier(body=CourierData.INCOMPLETE_BODY)
        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для создания учетной записи"
    

class TestLoginCourier:
    @allure.title("Тест логин курьера. Проверка: -курьер может авторизоваться; "
    "-успешный запрос возвращает id;"
    "-для авторизации нужно передать все обязательные поля")
    def test_login_courier_successful(self,courier_creation_and_clean_up):
        courier_creation_and_clean_up
        response = Methods.courier_login(body=CourierData.LOGIN_BODY)
        assert response.status_code == 200
        assert "id" in response.json()

    @allure.title("Тест логин курьера. Проверка: -система вернёт ошибку, если неправильно указать пароль") 
    def test_login_courier_wrong_password_error(self,courier_creation_and_clean_up):
        courier_creation_and_clean_up
        response=Methods.courier_login(body=CourierData.WRONG_PASSWORD_LOGIN_BODY)
        assert response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена"
        

    @allure.title("Тест логин курьера. Проверка: -система вернёт ошибку, если неправильно указать логин")
    def test_login_courier_wrong_login_error(self,courier_creation_and_clean_up):
        courier_creation_and_clean_up
        response=Methods.courier_login(body=CourierData.WRONG_LOGIN_LOGIN_BODY)
        assert response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена"
        
    @allure.title("Тест логин курьера. Проверка: -если какого-то поля нет, запрос возвращает ошибку")
    def test_login_courier_missing_field_error(self):
        response=Methods.courier_login(body=CourierData.INCOMPLETE_LOGIN_BODY)
        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для входа"
    
    @allure.title("Тест логин курьера. Проверка: -если авторизоваться под несуществующим пользователем, запрос возвращает ошибку")
    def test_login_nonexistent_courier_error(self):
        response=Methods.courier_login(body=CourierData.NOT_EXISTENT_LOGIN_BODY)
        assert response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена"


class TestCreateOrder:
    @allure.title("Тест создания заказа")
    @pytest.mark.parametrize("order_body", [
        DataForOrderCreate.ORDER_BODY1,
        DataForOrderCreate.ORDER_BODY2,
        DataForOrderCreate.ORDER_BODY3,
        DataForOrderCreate.ORDER_BODY4
    ])
    def test_create_order_successfull(self, order_body):
        response=Methods.create_order(body=order_body)
        assert response.status_code == 201
        assert "track" in response.json()
        Methods.cancel_order(order_track=response.json().get("track"))

class TestOrderList:
    @allure.title("Тест списока заказов. Проверка: - в тело ответа возвращается список заказов")
    def test_order_list_the_ordered_list_returned_in_responce_body_successful(self,courier_creation_and_clean_up):
        courier_creation_and_clean_up
        id = Methods.courier_login(body=CourierData.LOGIN_BODY).json().get("id")
        response=Methods.get_order_list(url=Url.ORDER_ENDPOINT, payload={"courierId": id})
        assert response.status_code == 200
        assert "orders" in response.json()
    
    # Добавлен тест для проверки соответствия данных заказа
    def test_order_list_the_order_list_is_matching_the_order_data_successful(self,courier_creation_and_clean_up):
        courier_creation_and_clean_up
        order_body=DataForOrderCreate.ORDER_BODY1
        Methods.create_order(body=order_body)
        id = Methods.courier_login(body=CourierData.LOGIN_BODY).json().get("id")
        response=Methods.get_order_list(url=Url.ORDER_ENDPOINT, payload={"courierId": id})
        orders = response.json().get("orders")
        for order in orders:
            if order["firstName"] == order_body["firstName"] and order["lastName"] == order_body["lastName"]:
                assert order["address"] == order_body["address"]
                assert order["metroStation"] == order_body["metroStation"]
                assert order["phone"] == order_body["phone"]
                assert order["rentTime"] == order_body["rentTime"]
                assert order["deliveryDate"] == order_body["deliveryDate"]
                assert order["color"] == order_body["color"]
                break

        