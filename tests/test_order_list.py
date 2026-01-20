import allure
from ..methods import Methods
from ..data import CourierData
from ..data import DataForOrderCreate
from ..urls import Url

class TestOrderList:
    @allure.title("Тест списка заказов: - в тело ответа возвращается список заказов")
    def test_order_list_the_ordered_list_returned_in_responce_body_successful(self,courier_creation_and_clean_up):
        login_body=courier_creation_and_clean_up
        id=Methods.get_courier_id(body={"login": login_body["login"], "password": login_body["password"]})
        response=Methods.get_order_list(url=Url.ORDER_ENDPOINT, payload={"courierId": id})
        assert response.status_code == 200
        assert "orders" in response.json()
        

    # Добавлен тест для проверки соответствия данных заказа
    def test_order_list_the_order_list_is_matching_the_order_data_successful(self,courier_creation_and_clean_up):
        login_body=courier_creation_and_clean_up
        order_body=DataForOrderCreate.ORDER_BODY1
        Methods.create_order(body=order_body)
        id=Methods.get_courier_id(body={"login": login_body["login"], "password": login_body["password"]})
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