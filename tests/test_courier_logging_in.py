import allure
from ..methods import Methods
from ..data import CourierData


class TestLoginCourier:
    @allure.title("Тест логин курьера. Проверка: -успешный логин с валидными данными")
    def test_login_courier_successful(self,courier_creation_and_clean_up):
        login_body = courier_creation_and_clean_up
        response = Methods.courier_login(body=login_body)
        assert response.status_code == 200
        assert "id" in response.json()
        

    @allure.title("Проверка: -система вернёт ошибку, если неправильно указать пароль") 
    def test_login_courier_wrong_password_error(self,courier_creation_and_clean_up):
        login_body = courier_creation_and_clean_up
        password="wrong_password"
        response=Methods.courier_login(body={"login": login_body["login"],"password": password})
        assert response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена"
        

    @allure.title("Проверка: -система вернёт ошибку, если неправильно указать логин")
    def test_login_courier_wrong_login_error(self):
        response=Methods.courier_login(body=CourierData.WRONG_LOGIN_LOGIN_BODY)
        assert response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена"
    

    @allure.title("Проверка: -если какого-то поля нет, запрос возвращает ошибку")
    def test_login_courier_missing_field_error(self):
        response=Methods.courier_login(body=CourierData.INCOMPLETE_LOGIN_BODY)
        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для входа"
    
    @allure.title("Проверка: -если авторизоваться под несуществующим пользователем, запрос возвращает ошибку")
    def test_login_nonexistent_courier_error(self):
        response=Methods.courier_login(body=CourierData.NOT_EXISTENT_LOGIN_BODY)
        assert response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена"

