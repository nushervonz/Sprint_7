class Url:
    MAIN_URL = "https://qa-scooter.praktikum-services.ru"
    COURIER_ENDPOINT = f"{MAIN_URL}/api/v1/courier"
    LOGIN_ENDPOINT = f"{MAIN_URL}/api/v1/courier/login"
    ORDER_ENDPOINT = f"{MAIN_URL}/api/v1/orders"
    DELETE_COURIER_ENDPOINT = f"{MAIN_URL}/api/v1/courier/{{courier_id}}"
    CANCEL_ORDER_ENDPOINT = f"{MAIN_URL}/api/v1/orders/cancel"    