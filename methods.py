import requests
import allure
from .urls import Url

class Methods:
    @staticmethod
    @allure.step("Создать курьера")
    def create_courier(body):
        return requests.post(url=Url.COURIER_ENDPOINT, json=body)

    @staticmethod
    @allure.step("Авторизовать курьера")
    def courier_login(body):
        return requests.post(url=Url.LOGIN_ENDPOINT, json=body) 
    
    @staticmethod
    @allure.step("Получить ID курьера по данным")
    def get_courier_id_by_data(login, password):
        return requests.post(url=Url.LOGIN_ENDPOINT, 
            json={"login": login, "password": password}
        )
    
    @staticmethod
    @allure.step("Получить ID курьера")
    def get_courier_id(body):
        response = requests.post(url=Url.LOGIN_ENDPOINT, json=body)
        if response.status_code == 200:
            return response.json().get("id")
        return None
         

    @staticmethod
    @allure.step("Создать заказ")
    def create_order(body):
        return requests.post(url=Url.ORDER_ENDPOINT, json=body)
    
    @staticmethod
    @allure.step("Отменить заказ")
    def cancel_order(order_track):
        return requests.put(url=Url.CANCEL_ORDER_ENDPOINT, json={"track": order_track})

    @staticmethod
    @allure.step("Получить список заказов")
    def get_order_list(url, payload=None):
        return requests.get(url, params=payload)

    @staticmethod
    @allure.step("Удалить курьера")
    def delete_courier(courier_id):
        return requests.delete(url=Url.DELETE_COURIER_ENDPOINT.format(courier_id=courier_id))
    