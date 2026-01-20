
import allure
from ..methods import Methods
from ..data import CourierData
 

class TestCreateCourier:
    @allure.title("Тест успешное создания курьера.")
    def test_create_courier_successful(self,courier_data_creation_and_clean_up):
        courier_body=courier_data_creation_and_clean_up
        response=Methods.create_courier(body=courier_body)
        assert response.status_code == 201
        assert response.json() == {"ok": True}
        

    @allure.title("Тест: -нельзя создать двух одинаковых курьеров")
    def test_create_the_same_courier_twice_not_allowed(self,courier_data_creation_and_clean_up):
        courier_body=courier_data_creation_and_clean_up
        Methods.create_courier(body=courier_body)      
        response= Methods.create_courier(body=courier_body)
        assert response.status_code == 409
        assert response.json()["message"] == "Этот логин уже используется. Попробуйте другой."
        
           
    @allure.title("Тест:-если одного из полей нет, запрос возвращает ошибку.")
    def test_create_courier_missing_field_error(self):
        response = Methods.create_courier(body=CourierData.INCOMPLETE_BODY)
        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для создания учетной записи"
