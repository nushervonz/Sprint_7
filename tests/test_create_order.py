import pytest
import allure
from ..methods import Methods
from ..data import DataForOrderCreate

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
