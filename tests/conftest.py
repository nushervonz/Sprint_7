import pytest
from ..methods import Methods
from ..data import CourierData

@pytest.fixture(scope="function")
def courier_creation_and_clean_up():
    courier_body = CourierData.CURRIER_BODY
    yield Methods.create_courier(body=courier_body)
    response = Methods.courier_login(body= {"login": courier_body["login"], "password": courier_body["password"]})                                   
    courier_id = response.json().get("id")
    Methods.delete_courier(courier_id)

    
